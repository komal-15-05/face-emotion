"""
Face Emotion Detection - Streamlit Web Application
===================================================
Interactive web application for real-time face emotion detection.

Features:
- Webcam integration
- Real-time emotion classification
- Confidence score visualization
- Clean and minimal UI

Author: Komal
Date: January 2026
"""

import streamlit as st
import cv2
import numpy as np
from tensorflow.keras.models import load_model
import os
from PIL import Image
import time

# ========================== PAGE CONFIGURATION ==========================
st.set_page_config(
    page_title="Face Emotion Detection",
    page_icon="😊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========================== CONFIGURATION ==========================
MODEL_PATH = 'model/emotion_model.h5'
CASCADE_PATH = 'haarcascade_frontalface_default.xml'
IMG_SIZE = 48

EMOTIONS = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']

# Emotion emojis
EMOTION_EMOJIS = {
    'Angry': '😠',
    'Disgust': '🤢',
    'Fear': '😨',
    'Happy': '😊',
    'Sad': '😢',
    'Surprise': '😲',
    'Neutral': '😐'
}


# ========================== CACHING ==========================
@st.cache_resource
def load_model_and_cascade():
    """
    Load model and Haar Cascade (cached for performance).
    """
    # Check if model exists
    if not os.path.exists(MODEL_PATH):
        st.error(f"❌ Model not found at {MODEL_PATH}")
        st.info("Please train the model first by running: `python train_model.py`")
        return None, None
    
    # Load model
    try:
        model = load_model(MODEL_PATH)
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")
        return None, None
    
    # Download Haar Cascade if not exists
    if not os.path.exists(CASCADE_PATH):
        download_haar_cascade()
    
    # Load Haar Cascade
    try:
        face_cascade = cv2.CascadeClassifier(CASCADE_PATH)
        if face_cascade.empty():
            st.error("❌ Failed to load Haar Cascade")
            return None, None
    except Exception as e:
        st.error(f"❌ Error loading Haar Cascade: {e}")
        return None, None
    
    return model, face_cascade


def download_haar_cascade():
    """
    Download Haar Cascade XML file.
    """
    import urllib.request
    
    url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
    
    try:
        with st.spinner("Downloading Haar Cascade..."):
            urllib.request.urlretrieve(url, CASCADE_PATH)
        st.success(f"✓ Haar Cascade downloaded successfully")
    except Exception as e:
        st.error(f"❌ Error downloading Haar Cascade: {e}")


# ========================== DETECTION FUNCTIONS ==========================
def detect_faces(image, face_cascade):
    """
    Detect faces in an image.
    """
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )
    return faces, gray


def predict_emotion(face_roi, model):
    """
    Predict emotion from face ROI.
    """
    face_roi = cv2.resize(face_roi, (IMG_SIZE, IMG_SIZE))
    face_roi = face_roi.astype('float32') / 255.0
    face_roi = face_roi.reshape(1, IMG_SIZE, IMG_SIZE, 1)
    
    predictions = model.predict(face_roi, verbose=0)
    emotion_idx = np.argmax(predictions[0])
    confidence = predictions[0][emotion_idx]
    emotion_label = EMOTIONS[emotion_idx]
    
    return emotion_label, confidence, predictions[0]


def draw_detections(image, faces, gray, model):
    """
    Draw face rectangles and emotion labels on image.
    """
    for (x, y, w, h) in faces:
        # Extract face ROI
        face_roi = gray[y:y+h, x:x+w]
        
        # Predict emotion
        emotion, confidence, _ = predict_emotion(face_roi, model)
        
        # Draw rectangle (green)
        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Draw label background
        text = f"{emotion}: {confidence*100:.1f}%"
        (text_width, text_height), _ = cv2.getTextSize(
            text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2
        )
        cv2.rectangle(
            image,
            (x, y - text_height - 10),
            (x + text_width, y),
            (0, 255, 0),
            -1
        )
        
        # Draw text
        cv2.putText(
            image,
            text,
            (x, y - 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 0),
            2
        )
    
    return image


# ========================== UI COMPONENTS ==========================
def sidebar_info():
    """
    Display sidebar information.
    """
    with st.sidebar:
        st.title("😊 Face Emotion Detection")
        st.markdown("---")
        
        st.subheader("📊 About")
        st.info(
            """
            This application detects faces and classifies emotions in real-time using:
            - **Haar Cascade** for face detection
            - **CNN Model** for emotion classification
            """
        )
        
        st.subheader("🎯 Detectable Emotions")
        for emotion in EMOTIONS:
            st.markdown(f"{EMOTION_EMOJIS[emotion]} **{emotion}**")
        
        st.markdown("---")
        
        st.subheader("ℹ️ Instructions")
        st.markdown(
            """
            1. Choose input source (Webcam/Image)
            2. For **Webcam**: Click "Start Detection"
            3. For **Image**: Upload an image file
            4. View detected emotions with confidence scores
            """
        )
        
        st.markdown("---")
        st.caption("Built with ❤️ using Streamlit & TensorFlow")


# ========================== MAIN APP ==========================
def main():
    """
    Main Streamlit application.
    """
    # Sidebar
    sidebar_info()
    
    # Main title
    st.title("🎭 Real-Time Face Emotion Detection")
    st.markdown("### AI-powered emotion recognition from faces")
    st.markdown("---")
    
    # Load model and cascade
    with st.spinner("Loading model..."):
        model, face_cascade = load_model_and_cascade()
    
    if model is None or face_cascade is None:
        st.error("❌ Failed to load model. Please check the setup.")
        st.stop()
    
    st.success("✓ Model loaded successfully!")
    
    # Input source selection
    st.subheader("📷 Select Input Source")
    input_mode = st.radio(
        "Choose input:",
        ["Webcam", "Upload Image"],
        horizontal=True
    )
    
    st.markdown("---")
    
    # ================== WEBCAM MODE ==================
    if input_mode == "Webcam":
        st.subheader("🎥 Webcam Detection")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.info("Click 'Start Detection' to begin real-time emotion detection")
        
        with col2:
            start_detection = st.button("🚀 Start Detection", type="primary")
        
        if start_detection:
            # Create placeholders
            video_placeholder = st.empty()
            status_placeholder = st.empty()
            emotion_placeholder = st.empty()
            stop_button = st.button("⏹️ Stop Detection")
            
            # Open webcam
            cap = cv2.VideoCapture(0)
            
            if not cap.isOpened():
                st.error("❌ Could not open webcam. Please check your camera.")
                return
            
            frame_count = 0
            detected_emotions = []
            
            while cap.isOpened() and not stop_button:
                ret, frame = cap.read()
                
                if not ret:
                    st.error("❌ Failed to capture frame")
                    break
                
                frame_count += 1
                
                # Detect faces
                faces, gray = detect_faces(frame, face_cascade)
                
                # Draw detections
                if len(faces) > 0:
                    frame = draw_detections(frame, faces, gray, model)
                    
                    # Get primary emotion from first face
                    face_roi = gray[faces[0][1]:faces[0][1]+faces[0][3], 
                                   faces[0][0]:faces[0][0]+faces[0][2]]
                    emotion, confidence, predictions = predict_emotion(face_roi, model)
                    detected_emotions.append(emotion)
                    
                    # Display emotion info
                    with emotion_placeholder.container():
                        st.markdown("### Detected Emotion")
                        col_a, col_b = st.columns(2)
                        
                        with col_a:
                            st.markdown(f"## {EMOTION_EMOJIS[emotion]} **{emotion}**")
                        
                        with col_b:
                            st.metric("Confidence", f"{confidence*100:.1f}%")
                        
                        # Emotion probabilities
                        st.markdown("#### Emotion Probabilities")
                        for i, (emo, prob) in enumerate(zip(EMOTIONS, predictions)):
                            st.progress(float(prob), text=f"{emo}: {prob*100:.1f}%")
                
                # Convert BGR to RGB
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # Display frame
                video_placeholder.image(frame_rgb, channels="RGB", use_container_width=True)
                
                # Update status
                status_placeholder.info(f"Frames processed: {frame_count} | Faces detected: {len(faces)}")
                
                # Small delay
                time.sleep(0.03)
            
            # Cleanup
            cap.release()
            st.success(f"✓ Detection stopped. Processed {frame_count} frames.")
    
    # ================== IMAGE UPLOAD MODE ==================
    else:
        st.subheader("📤 Upload Image")
        
        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=['jpg', 'jpeg', 'png'],
            help="Upload an image containing faces"
        )
        
        if uploaded_file is not None:
            # Load image
            image = Image.open(uploaded_file)
            image_np = np.array(image)
            
            # Convert RGB to BGR for OpenCV
            if len(image_np.shape) == 2:
                image_bgr = cv2.cvtColor(image_np, cv2.COLOR_GRAY2BGR)
            else:
                image_bgr = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)
            
            # Create columns
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Original Image")
                st.image(image, use_container_width=True)
            
            # Process image
            with st.spinner("Detecting emotions..."):
                faces, gray = detect_faces(image_bgr, face_cascade)
                
                if len(faces) == 0:
                    st.warning("⚠️ No faces detected in the image")
                else:
                    # Draw detections
                    result_image = draw_detections(image_bgr.copy(), faces, gray, model)
                    result_rgb = cv2.cvtColor(result_image, cv2.COLOR_BGR2RGB)
                    
                    with col2:
                        st.markdown("#### Detected Emotions")
                        st.image(result_rgb, use_container_width=True)
                    
                    # Display emotion details
                    st.markdown("---")
                    st.subheader(f"🎯 Detected {len(faces)} Face(s)")
                    
                    for i, (x, y, w, h) in enumerate(faces):
                        face_roi = gray[y:y+h, x:x+w]
                        emotion, confidence, predictions = predict_emotion(face_roi, model)
                        
                        with st.expander(f"Face {i+1}: {EMOTION_EMOJIS[emotion]} {emotion} ({confidence*100:.1f}%)"):
                            # Show emotion probabilities
                            for emo, prob in zip(EMOTIONS, predictions):
                                st.progress(float(prob), text=f"{emo}: {prob*100:.1f}%")


if __name__ == "__main__":
    main()
