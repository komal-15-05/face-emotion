"""
Face Emotion Detection - CNN Model Training Script
===================================================
This script trains a Convolutional Neural Network (CNN) to classify facial emotions.
Dataset: FER-2013 (or similar) - 7 emotions: Angry, Disgust, Fear, Happy, Sad, Surprise, Neutral
Images: Grayscale 48x48 pixels

Author: Komal
Date: January 2026
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Dense, Dropout, Flatten, BatchNormalization
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from tensorflow.keras.utils import to_categorical
import warnings
warnings.filterwarnings('ignore')

# ========================== CONFIGURATION ==========================
IMG_SIZE = 48
BATCH_SIZE = 64
EPOCHS = 50
LEARNING_RATE = 0.001
NUM_CLASSES = 7

# Emotion labels
EMOTIONS = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']

# Paths
TRAIN_DIR = 'dataset/train'
TEST_DIR = 'dataset/test'
MODEL_PATH = 'model/emotion_model.h5'


# ========================== DATA LOADING ==========================
def load_data_from_directory(data_dir):
    """
    Load images and labels from directory structure.
    Expected structure: data_dir/emotion_name/*.jpg
    """
    print(f"Loading data from {data_dir}...")
    
    images = []
    labels = []
    
    if not os.path.exists(data_dir):
        print(f"Warning: {data_dir} does not exist. Please organize your dataset.")
        return np.array([]), np.array([])
    
    emotion_folders = [f for f in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, f))]
    
    if not emotion_folders:
        print(f"No emotion folders found in {data_dir}")
        return np.array([]), np.array([])
    
    for emotion_idx, emotion in enumerate(emotion_folders):
        emotion_path = os.path.join(data_dir, emotion)
        for img_file in os.listdir(emotion_path):
            if img_file.endswith(('.jpg', '.png', '.jpeg')):
                img_path = os.path.join(emotion_path, img_file)
                try:
                    # Read image in grayscale
                    img = plt.imread(img_path)
                    if len(img.shape) == 3:
                        img = np.mean(img, axis=2)  # Convert to grayscale
                    
                    # Resize to 48x48
                    from scipy.ndimage import zoom
                    scale = IMG_SIZE / img.shape[0]
                    img_resized = zoom(img, scale)
                    
                    images.append(img_resized)
                    labels.append(emotion_idx)
                except Exception as e:
                    print(f"Error loading {img_path}: {e}")
                    continue
    
    images = np.array(images)
    labels = np.array(labels)
    
    print(f"Loaded {len(images)} images from {data_dir}")
    return images, labels


def load_fer2013_csv(csv_path='fer2013.csv'):
    """
    Alternative: Load FER-2013 dataset from CSV file.
    Download from: https://www.kaggle.com/datasets/msambare/fer2013
    """
    print(f"Loading data from {csv_path}...")
    
    if not os.path.exists(csv_path):
        print(f"CSV file not found: {csv_path}")
        print("Please download FER-2013 dataset or organize images in dataset/train and dataset/test folders")
        return None, None, None, None
    
    df = pd.read_csv(csv_path)
    
    # Convert pixel strings to numpy arrays
    pixels = df['pixels'].tolist()
    images = np.array([np.fromstring(pixel, dtype=int, sep=' ').reshape(IMG_SIZE, IMG_SIZE) for pixel in pixels])
    labels = df['emotion'].values
    
    # Split into train and test
    train_images = images[df['Usage'] == 'Training']
    train_labels = labels[df['Usage'] == 'Training']
    test_images = images[df['Usage'] != 'Training']
    test_labels = labels[df['Usage'] != 'Training']
    
    print(f"Loaded {len(train_images)} training images and {len(test_images)} test images")
    
    return train_images, train_labels, test_images, test_labels


# ========================== DATA PREPROCESSING ==========================
def preprocess_data(images, labels):
    """
    Preprocess images: normalize and reshape.
    One-hot encode labels.
    """
    print("Preprocessing data...")
    
    # Normalize pixel values to [0, 1]
    images = images.astype('float32') / 255.0
    
    # Reshape for CNN: (samples, height, width, channels)
    images = images.reshape(-1, IMG_SIZE, IMG_SIZE, 1)
    
    # One-hot encode labels
    labels = to_categorical(labels, NUM_CLASSES)
    
    print(f"Images shape: {images.shape}")
    print(f"Labels shape: {labels.shape}")
    
    return images, labels


# ========================== MODEL ARCHITECTURE ==========================
def build_cnn_model():
    """
    Build CNN model for emotion classification.
    Architecture:
    - 4 Conv blocks with BatchNorm and MaxPooling
    - Dropout for regularization
    - Dense layers with softmax output
    """
    print("Building CNN model...")
    
    model = Sequential([
        # Block 1
        Conv2D(64, (3, 3), activation='relu', padding='same', input_shape=(IMG_SIZE, IMG_SIZE, 1)),
        BatchNormalization(),
        Conv2D(64, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D(pool_size=(2, 2)),
        Dropout(0.25),
        
        # Block 2
        Conv2D(128, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        Conv2D(128, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D(pool_size=(2, 2)),
        Dropout(0.25),
        
        # Block 3
        Conv2D(256, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        Conv2D(256, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D(pool_size=(2, 2)),
        Dropout(0.25),
        
        # Block 4
        Conv2D(512, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        Conv2D(512, (3, 3), activation='relu', padding='same'),
        BatchNormalization(),
        MaxPooling2D(pool_size=(2, 2)),
        Dropout(0.25),
        
        # Flatten and Dense layers
        Flatten(),
        Dense(512, activation='relu'),
        BatchNormalization(),
        Dropout(0.5),
        Dense(256, activation='relu'),
        BatchNormalization(),
        Dropout(0.5),
        Dense(NUM_CLASSES, activation='softmax')
    ])
    
    # Compile model
    model.compile(
        optimizer=Adam(learning_rate=LEARNING_RATE),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    print(model.summary())
    return model


# ========================== TRAINING ==========================
def train_model(model, train_images, train_labels, test_images, test_labels):
    """
    Train the CNN model with data augmentation and callbacks.
    """
    print("Starting training...")
    
    # Data augmentation for better generalization
    train_datagen = ImageDataGenerator(
        rotation_range=15,
        width_shift_range=0.1,
        height_shift_range=0.1,
        horizontal_flip=True,
        zoom_range=0.1
    )
    
    train_datagen.fit(train_images)
    
    # Callbacks
    checkpoint = ModelCheckpoint(
        MODEL_PATH,
        monitor='val_accuracy',
        save_best_only=True,
        mode='max',
        verbose=1
    )
    
    early_stop = EarlyStopping(
        monitor='val_loss',
        patience=10,
        restore_best_weights=True,
        verbose=1
    )
    
    reduce_lr = ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=5,
        min_lr=1e-7,
        verbose=1
    )
    
    # Train
    history = model.fit(
        train_datagen.flow(train_images, train_labels, batch_size=BATCH_SIZE),
        validation_data=(test_images, test_labels),
        epochs=EPOCHS,
        callbacks=[checkpoint, early_stop, reduce_lr],
        verbose=1
    )
    
    return history


# ========================== VISUALIZATION ==========================
def plot_training_history(history):
    """
    Plot training and validation accuracy/loss curves.
    """
    print("Plotting training history...")
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Accuracy
    axes[0].plot(history.history['accuracy'], label='Train Accuracy')
    axes[0].plot(history.history['val_accuracy'], label='Validation Accuracy')
    axes[0].set_title('Model Accuracy')
    axes[0].set_xlabel('Epoch')
    axes[0].set_ylabel('Accuracy')
    axes[0].legend()
    axes[0].grid(True)
    
    # Loss
    axes[1].plot(history.history['loss'], label='Train Loss')
    axes[1].plot(history.history['val_loss'], label='Validation Loss')
    axes[1].set_title('Model Loss')
    axes[1].set_xlabel('Epoch')
    axes[1].set_ylabel('Loss')
    axes[1].legend()
    axes[1].grid(True)
    
    plt.tight_layout()
    plt.savefig('model/training_history.png', dpi=300)
    print("Training history saved to model/training_history.png")
    plt.show()


# ========================== EVALUATION ==========================
def evaluate_model(model, test_images, test_labels):
    """
    Evaluate model on test data.
    """
    print("\nEvaluating model on test data...")
    
    test_loss, test_accuracy = model.evaluate(test_images, test_labels, verbose=1)
    
    print(f"\n{'='*50}")
    print(f"Test Accuracy: {test_accuracy * 100:.2f}%")
    print(f"Test Loss: {test_loss:.4f}")
    print(f"{'='*50}\n")
    
    return test_accuracy, test_loss


# ========================== MAIN EXECUTION ==========================
def main():
    """
    Main execution pipeline.
    """
    print("\n" + "="*70)
    print(" FACE EMOTION DETECTION - CNN MODEL TRAINING ".center(70))
    print("="*70 + "\n")
    
    # Option 1: Load from CSV (FER-2013 format)
    # Uncomment if you have fer2013.csv
    # train_images, train_labels, test_images, test_labels = load_fer2013_csv('fer2013.csv')
    
    # Option 2: Load from directory structure
    train_images, train_labels = load_data_from_directory(TRAIN_DIR)
    test_images, test_labels = load_data_from_directory(TEST_DIR)
    
    # Check if data was loaded
    if len(train_images) == 0 or len(test_images) == 0:
        print("\n" + "="*70)
        print(" DATASET SETUP REQUIRED ".center(70))
        print("="*70)
        print("\nPlease organize your dataset in one of the following ways:\n")
        print("Option 1: Directory Structure")
        print("-" * 70)
        print("dataset/")
        print("  ├── train/")
        print("  │   ├── angry/")
        print("  │   ├── disgust/")
        print("  │   ├── fear/")
        print("  │   ├── happy/")
        print("  │   ├── sad/")
        print("  │   ├── surprise/")
        print("  │   └── neutral/")
        print("  └── test/")
        print("      ├── angry/")
        print("      └── ... (same structure)")
        print("\nOption 2: FER-2013 CSV")
        print("-" * 70)
        print("Download fer2013.csv and uncomment the CSV loading code in main()")
        print("Dataset: https://www.kaggle.com/datasets/msambare/fer2013")
        print("\n" + "="*70 + "\n")
        return
    
    # Preprocess data
    train_images, train_labels = preprocess_data(train_images, train_labels)
    test_images, test_labels = preprocess_data(test_images, test_labels)
    
    # Build model
    model = build_cnn_model()
    
    # Train model
    history = train_model(model, train_images, train_labels, test_images, test_labels)
    
    # Plot training history
    plot_training_history(history)
    
    # Evaluate model
    evaluate_model(model, test_images, test_labels)
    
    print("\n✓ Training completed successfully!")
    print(f"✓ Model saved to: {MODEL_PATH}")
    print(f"✓ Training history plot saved to: model/training_history.png")
    print("\nNext steps:")
    print("  1. Run 'python detect_emotion.py' for image/webcam detection")
    print("  2. Run 'streamlit run app.py' for interactive web app")
    print("\n" + "="*70 + "\n")


if __name__ == "__main__":
    main()
