"""
Face Emotion Detection - Real-time Detection Script
====================================================
This script detects faces and classifies emotions from:
1. Static images
2. Real-time webcam feed

Uses:
- Haar Cascade for face detection
- Trained CNN model for emotion classification

Author: Komal
Date: January 2026
"""

import cv2
import numpy as np
from tensorflow.keras.models import load_model
import argparse
import os

# ========================== CONFIGURATION ==========================
MODEL_PATH = 'model/emotion_model.h5'
CASCADE_PATH = 'haarcascade_frontalface_default.xml'
IMG_SIZE = 48

# Emotion labels (must match training order)
EMOTIONS = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']

# Colors for each emotion (BGR format)
EMOTION_COLORS = {
    'Angry': (0, 0, 255),      # Red
    'Disgust': (0, 255, 0),     # Green
    'Fear': (128, 0, 128),      # Purple
    'Happy': (0, 255, 255),     # Yellow
    'Sad': (255, 0, 0),         # Blue
    'Surprise': (255, 165, 0),  # Orange
    'Neutral': (128, 128, 128)  # Gray
}


# ========================== INITIALIZATION ==========================
def initialize_model_and_cascade():
    """
    Load the trained model and Haar Cascade classifier.
    """
    print("Loading emotion detection model...")
    
    # Check if model exists
    if not os.path.exists(MODEL_PATH):
        print(f"\n❌ Error: Model not found at {MODEL_PATH}")
        print("Please train the model first by running: python train_model.py")
        return None, None
    
    # Load trained model
    try:
        model = load_model(MODEL_PATH)
        print("✓ Model loaded successfully")
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return None, None
    
    # Check if Haar Cascade exists
    if not os.path.exists(CASCADE_PATH):
        print(f"\n❌ Error: Haar Cascade file not found at {CASCADE_PATH}")
        print("Downloading Haar Cascade file...")
        download_haar_cascade()
    
    # Load Haar Cascade
    try:
        face_cascade = cv2.CascadeClassifier(CASCADE_PATH)
        if face_cascade.empty():
            print("❌ Error: Failed to load Haar Cascade")
            return None, None
        print("✓ Haar Cascade loaded successfully")
    except Exception as e:
        print(f"❌ Error loading Haar Cascade: {e}")
        return None, None
    
    return model, face_cascade


def download_haar_cascade():
    """
    Download Haar Cascade XML file from OpenCV repository.
    """
    import urllib.request
    
    url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
    
    try:
        print("Downloading Haar Cascade from OpenCV repository...")
        urllib.request.urlretrieve(url, CASCADE_PATH)
        print(f"✓ Haar Cascade downloaded successfully to {CASCADE_PATH}")
    except Exception as e:
        print(f"❌ Error downloading Haar Cascade: {e}")
        print("Please download manually from:")
        print(url)


# ========================== FACE DETECTION ==========================
def detect_faces(image, face_cascade):
    """
    Detect faces in an image using Haar Cascade.
    Returns list of face coordinates.
    """
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30),
        flags=cv2.CASCADE_SCALE_IMAGE
    )
    
    return faces, gray


# ========================== EMOTION PREDICTION ==========================
def predict_emotion(face_roi, model):
    """
    Predict emotion from a face region of interest (ROI).
    Returns emotion label and confidence score.
    """
    # Preprocess face ROI
    face_roi = cv2.resize(face_roi, (IMG_SIZE, IMG_SIZE))
    face_roi = face_roi.astype('float32') / 255.0
    face_roi = face_roi.reshape(1, IMG_SIZE, IMG_SIZE, 1)
    
    # Predict emotion
    predictions = model.predict(face_roi, verbose=0)
    emotion_idx = np.argmax(predictions[0])
    confidence = predictions[0][emotion_idx]
    emotion_label = EMOTIONS[emotion_idx]
    
    return emotion_label, confidence, predictions[0]


# ========================== VISUALIZATION ==========================
def draw_face_rectangle(image, x, y, w, h, emotion, confidence):
    """
    Draw rectangle around face with emotion label.
    """
    color = EMOTION_COLORS.get(emotion, (255, 255, 255))
    
    # Draw rectangle around face
    cv2.rectangle(image, (x, y), (x+w, y+h), color, 2)
    
    # Prepare text
    text = f"{emotion}: {confidence*100:.1f}%"
    
    # Calculate text size for background
    (text_width, text_height), baseline = cv2.getTextSize(
        text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2
    )
    
    # Draw background rectangle for text
    cv2.rectangle(
        image,
        (x, y - text_height - 10),
        (x + text_width, y),
        color,
        -1
    )
    
    # Draw text
    cv2.putText(
        image,
        text,
        (x, y - 5),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )


def draw_emotion_bar(image, predictions):
    """
    Draw emotion probability bar chart on the image.
    """
    bar_height = 20
    bar_width = 200
    start_y = 10
    start_x = image.shape[1] - bar_width - 10
    
    for i, (emotion, prob) in enumerate(zip(EMOTIONS, predictions)):
        y = start_y + i * (bar_height + 5)
        
        # Background bar
        cv2.rectangle(
            image,
            (start_x, y),
            (start_x + bar_width, y + bar_height),
            (50, 50, 50),
            -1
        )
        
        # Probability bar
        prob_width = int(bar_width * prob)
        color = EMOTION_COLORS.get(emotion, (255, 255, 255))
        cv2.rectangle(
            image,
            (start_x, y),
            (start_x + prob_width, y + bar_height),
            color,
            -1
        )
        
        # Text
        text = f"{emotion}: {prob*100:.1f}%"
        cv2.putText(
            image,
            text,
            (start_x - 120, y + 15),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            (255, 255, 255),
            1
        )


# ========================== IMAGE DETECTION ==========================
def detect_emotion_image(image_path, model, face_cascade, show_bars=True):
    """
    Detect and classify emotions in a static image.
    """
    print(f"\nProcessing image: {image_path}")
    
    # Read image
    if not os.path.exists(image_path):
        print(f"❌ Error: Image not found at {image_path}")
        return
    
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"❌ Error: Failed to load image from {image_path}")
        return
    
    # Detect faces
    faces, gray = detect_faces(image, face_cascade)
    
    print(f"Detected {len(faces)} face(s)")
    
    # Process each face
    for i, (x, y, w, h) in enumerate(faces):
        # Extract face ROI
        face_roi = gray[y:y+h, x:x+w]
        
        # Predict emotion
        emotion, confidence, predictions = predict_emotion(face_roi, model)
        
        print(f"  Face {i+1}: {emotion} ({confidence*100:.2f}%)")
        
        # Draw on image
        draw_face_rectangle(image, x, y, w, h, emotion, confidence)
        
        # Draw emotion bars for first face
        if i == 0 and show_bars:
            draw_emotion_bar(image, predictions)
    
    # Display result
    cv2.imshow('Face Emotion Detection', image)
    print("\nPress any key to close the window...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    # Save result
    output_path = image_path.replace('.', '_detected.')
    cv2.imwrite(output_path, image)
    print(f"✓ Result saved to: {output_path}")


# ========================== WEBCAM DETECTION ==========================
def detect_emotion_webcam(model, face_cascade, show_bars=True):
    """
    Detect and classify emotions in real-time from webcam.
    """
    print("\nStarting webcam emotion detection...")
    print("Press 'q' to quit, 'b' to toggle emotion bars, 's' to save screenshot")
    
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open webcam")
        return
    
    frame_count = 0
    screenshot_count = 0
    show_emotion_bars = show_bars
    
    while True:
        # Read frame
        ret, frame = cap.read()
        
        if not ret:
            print("❌ Error: Failed to capture frame")
            break
        
        frame_count += 1
        
        # Detect faces (process every frame for smooth detection)
        faces, gray = detect_faces(frame, face_cascade)
        
        # Process each face
        for i, (x, y, w, h) in enumerate(faces):
            # Extract face ROI
            face_roi = gray[y:y+h, x:x+w]
            
            # Predict emotion
            emotion, confidence, predictions = predict_emotion(face_roi, model)
            
            # Draw on frame
            draw_face_rectangle(frame, x, y, w, h, emotion, confidence)
            
            # Draw emotion bars for first face
            if i == 0 and show_emotion_bars:
                draw_emotion_bar(frame, predictions)
        
        # Add instructions
        cv2.putText(
            frame,
            "Press 'q' to quit | 'b' to toggle bars | 's' to save",
            (10, frame.shape[0] - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )
        
        # Display frame
        cv2.imshow('Face Emotion Detection - Webcam', frame)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord('q'):
            print("\nQuitting...")
            break
        elif key == ord('b'):
            show_emotion_bars = not show_emotion_bars
            print(f"Emotion bars: {'ON' if show_emotion_bars else 'OFF'}")
        elif key == ord('s'):
            screenshot_path = f'screenshot_{screenshot_count}.jpg'
            cv2.imwrite(screenshot_path, frame)
            print(f"✓ Screenshot saved: {screenshot_path}")
            screenshot_count += 1
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print(f"\n✓ Processed {frame_count} frames")


# ========================== MAIN ==========================
def main():
    """
    Main execution function with argument parsing.
    """
    # Parse arguments
    parser = argparse.ArgumentParser(description='Face Emotion Detection')
    parser.add_argument(
        '--mode',
        type=str,
        choices=['image', 'webcam'],
        default='webcam',
        help='Detection mode: image or webcam (default: webcam)'
    )
    parser.add_argument(
        '--image',
        type=str,
        help='Path to image file (required for image mode)'
    )
    parser.add_argument(
        '--no-bars',
        action='store_true',
        help='Hide emotion probability bars'
    )
    
    args = parser.parse_args()
    
    print("\n" + "="*70)
    print(" FACE EMOTION DETECTION ".center(70))
    print("="*70 + "\n")
    
    # Initialize model and cascade
    model, face_cascade = initialize_model_and_cascade()
    
    if model is None or face_cascade is None:
        print("\n❌ Failed to initialize. Exiting...")
        return
    
    # Run detection based on mode
    if args.mode == 'image':
        if not args.image:
            print("❌ Error: Please provide image path using --image argument")
            print("Example: python detect_emotion.py --mode image --image path/to/image.jpg")
            return
        detect_emotion_image(args.image, model, face_cascade, show_bars=not args.no_bars)
    else:
        detect_emotion_webcam(model, face_cascade, show_bars=not args.no_bars)
    
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    main()
