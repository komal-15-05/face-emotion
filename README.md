# 🎭 Face Emotion Detection System

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15-orange)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.29-red)

A complete, production-ready **Face Emotion Detection** system that detects human faces from images and real-time webcam feed and classifies facial emotions using Deep Learning.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Detected Emotions](#detected-emotions)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Model Architecture](#model-architecture)
- [Dataset](#dataset)
- [Installation](#installation)
- [Usage](#usage)
- [Results](#results)
- [Interview Q&A](#interview-qa)
- [Future Improvements](#future-improvements)
- [License](#license)

---

## 🎯 Overview

This project implements a **Convolutional Neural Network (CNN)** to classify facial emotions into 7 categories:
- 😠 Angry
- 🤢 Disgust
- 😨 Fear
- 😊 Happy
- 😢 Sad
- 😲 Surprise
- 😐 Neutral

The system uses **Haar Cascade** for face detection and a trained **CNN model** for emotion classification, making it suitable for:
- Real-time webcam emotion detection
- Image-based emotion analysis
- Interview projects and ML portfolios
- Research and educational purposes

---

## ✨ Features

✅ **Face Detection** using Haar Cascade Classifier  
✅ **Emotion Classification** using CNN (7 emotions)  
✅ **Real-time Webcam Detection** with live emotion tracking  
✅ **Image Upload Support** for static image analysis  
✅ **Confidence Scores** for each prediction  
✅ **Interactive Web UI** using Streamlit  
✅ **Emotion Probability Visualization** with progress bars  
✅ **Modular & Clean Code** - interview-ready  
✅ **Production-Ready** with error handling  

---

## 😊 Detected Emotions

| Emotion | Emoji | Description |
|---------|-------|-------------|
| Angry | 😠 | Frustration, anger, irritation |
| Disgust | 🤢 | Dislike, revulsion |
| Fear | 😨 | Anxiety, worry, fear |
| Happy | 😊 | Joy, happiness, contentment |
| Sad | 😢 | Sadness, sorrow, disappointment |
| Surprise | 😲 | Shock, amazement, surprise |
| Neutral | 😐 | Calm, neutral expression |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.8+ |
| **Deep Learning** | TensorFlow / Keras |
| **Computer Vision** | OpenCV |
| **Face Detection** | Haar Cascade Classifier |
| **Web Framework** | Streamlit |
| **Data Processing** | NumPy, Pandas |
| **Visualization** | Matplotlib, Seaborn |
| **Image Processing** | PIL, SciPy |

---

## 📁 Project Structure

```
Face-Emotion-Detection/
│
├── dataset/                      # Dataset directory
│   ├── train/                    # Training images
│   │   ├── angry/
│   │   ├── disgust/
│   │   ├── fear/
│   │   ├── happy/
│   │   ├── sad/
│   │   ├── surprise/
│   │   └── neutral/
│   └── test/                     # Test images (same structure)
│
├── model/                        # Trained model directory
│   ├── emotion_model.h5          # Trained CNN model
│   └── training_history.png      # Training curves
│
├── train_model.py                # CNN training script
├── detect_emotion.py             # Image/webcam detection script
├── app.py                        # Streamlit web application
├── haarcascade_frontalface_default.xml  # Haar Cascade (auto-downloaded)
├── requirements.txt              # Python dependencies
└── README.md                     # Project documentation
```

---

## 🧠 Model Architecture

### CNN Architecture Details

```
Input: 48x48 Grayscale Image
│
├── Conv Block 1
│   ├── Conv2D (64 filters, 3x3, ReLU)
│   ├── BatchNormalization
│   ├── Conv2D (64 filters, 3x3, ReLU)
│   ├── BatchNormalization
│   ├── MaxPooling2D (2x2)
│   └── Dropout (0.25)
│
├── Conv Block 2
│   ├── Conv2D (128 filters, 3x3, ReLU)
│   ├── BatchNormalization
│   ├── Conv2D (128 filters, 3x3, ReLU)
│   ├── BatchNormalization
│   ├── MaxPooling2D (2x2)
│   └── Dropout (0.25)
│
├── Conv Block 3
│   ├── Conv2D (256 filters, 3x3, ReLU)
│   ├── BatchNormalization
│   ├── Conv2D (256 filters, 3x3, ReLU)
│   ├── BatchNormalization
│   ├── MaxPooling2D (2x2)
│   └── Dropout (0.25)
│
├── Conv Block 4
│   ├── Conv2D (512 filters, 3x3, ReLU)
│   ├── BatchNormalization
│   ├── Conv2D (512 filters, 3x3, ReLU)
│   ├── BatchNormalization
│   ├── MaxPooling2D (2x2)
│   └── Dropout (0.25)
│
├── Flatten
│
├── Dense Layer 1 (512 units, ReLU)
│   ├── BatchNormalization
│   └── Dropout (0.5)
│
├── Dense Layer 2 (256 units, ReLU)
│   ├── BatchNormalization
│   └── Dropout (0.5)
│
└── Output Layer (7 units, Softmax)

Total Parameters: ~5.5M
Optimizer: Adam (lr=0.001)
Loss: Categorical Crossentropy
```

### Key Features:
- **4 Convolutional Blocks** with increasing filter depth (64→128→256→512)
- **BatchNormalization** for stable training
- **Dropout Regularization** to prevent overfitting
- **Data Augmentation** (rotation, shift, flip, zoom)
- **Early Stopping** with learning rate reduction

---

## 📊 Dataset

### FER-2013 Dataset

- **Source**: [Kaggle FER-2013](https://www.kaggle.com/datasets/msambare/fer2013)
- **Images**: ~35,000 grayscale images
- **Size**: 48×48 pixels
- **Classes**: 7 emotions (equal distribution)
- **Format**: Grayscale PNG/JPG

### Dataset Organization

**Option 1: Directory Structure (Recommended)**
```
dataset/
├── train/
│   ├── angry/      (4000 images)
│   ├── disgust/    (600 images)
│   ├── fear/       (5000 images)
│   ├── happy/      (9000 images)
│   ├── sad/        (6000 images)
│   ├── surprise/   (4000 images)
│   └── neutral/    (6000 images)
└── test/           (similar structure with 20% data)
```

**Option 2: CSV Format**
- Download `fer2013.csv` from Kaggle
- Uncomment CSV loading code in `train_model.py`

### Data Preprocessing
1. Convert to grayscale (if needed)
2. Resize to 48×48 pixels
3. Normalize pixel values to [0, 1]
4. One-hot encode labels
5. Apply data augmentation

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Webcam (for real-time detection)
- 4GB+ RAM (8GB recommended)
- GPU (optional, for faster training)

### Step 1: Clone or Download Project
```bash
cd "c:\Users\komal\OneDrive\Desktop\face emotion"
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download Dataset

**Option A: Kaggle FER-2013**
```bash
# Download from: https://www.kaggle.com/datasets/msambare/fer2013
# Extract images to dataset/train and dataset/test folders
```

**Option B: Custom Dataset**
```bash
# Organize your images in the structure shown above
# Ensure images are 48x48 grayscale
```

### Step 5: Verify Installation
```bash
python -c "import tensorflow; import cv2; import streamlit; print('✓ All packages installed')"
```

---

## 💻 Usage

### 1. Train the Model

```bash
python train_model.py
```

**Training Process:**
- Loads images from `dataset/train` and `dataset/test`
- Preprocesses and augments data
- Trains CNN for up to 50 epochs (early stopping enabled)
- Saves best model to `model/emotion_model.h5`
- Generates training curves in `model/training_history.png`

**Expected Output:**
```
================================================================================
                   FACE EMOTION DETECTION - CNN MODEL TRAINING
================================================================================

Loading data from dataset/train...
Loaded 28709 images from dataset/train
Loading data from dataset/test...
Loaded 7178 images from dataset/test
Preprocessing data...
Images shape: (28709, 48, 48, 1)
Labels shape: (28709, 7)
Building CNN model...
...
Epoch 50/50
450/450 [==============================] - 45s 100ms/step - loss: 0.8234 - accuracy: 0.7125 - val_loss: 0.9456 - val_accuracy: 0.6789

✓ Training completed successfully!
✓ Model saved to: model/emotion_model.h5
```

---

### 2. Detect Emotions from Webcam

```bash
python detect_emotion.py --mode webcam
```

**Controls:**
- Press `q` to quit
- Press `b` to toggle emotion probability bars
- Press `s` to save screenshot

**Output:**
- Real-time face detection with bounding boxes
- Live emotion classification with confidence scores
- Emotion probability bars (toggle with 'b')

---

### 3. Detect Emotions from Image

```bash
python detect_emotion.py --mode image --image path/to/image.jpg
```

**Example:**
```bash
python detect_emotion.py --mode image --image test_image.jpg
```

**Output:**
- Detected faces with emotion labels
- Confidence scores for each face
- Saved result: `test_image_detected.jpg`

---

### 4. Run Streamlit Web App

```bash
streamlit run app.py
```

**Features:**
- **Webcam Mode**: Real-time emotion detection
- **Image Upload**: Analyze uploaded images
- **Interactive UI**: Emotion probabilities, confidence scores
- **Clean Design**: Minimal and user-friendly

**Access:** Open browser at `http://localhost:8501`

---

## 📈 Results

### Expected Performance

| Metric | Training | Validation |
|--------|----------|------------|
| **Accuracy** | 71-75% | 65-70% |
| **Loss** | 0.80-0.90 | 0.90-1.00 |

### Sample Predictions

```
Image: happy_face.jpg
Prediction: Happy (92.3%)

Image: sad_face.jpg
Prediction: Sad (87.1%)

Image: angry_face.jpg
Prediction: Angry (89.5%)
```

### Training Curves

After training, check `model/training_history.png` for:
- Accuracy vs. Epochs
- Loss vs. Epochs
- Training vs. Validation curves

---

## 🎓 Interview Q&A

### Common Interview Questions

**Q1: Why did you choose CNN for this project?**  
**A:** CNNs are ideal for image classification as they automatically learn spatial hierarchies of features through convolutional layers. For emotion detection, CNNs can learn patterns like edges, textures, and facial features that are crucial for distinguishing emotions.

**Q2: How does Haar Cascade work?**  
**A:** Haar Cascade is a machine learning object detection algorithm that uses Haar-like features and a cascade of classifiers. It scans the image at multiple scales and detects faces based on trained patterns. It's fast and efficient for real-time detection.

**Q3: What is the purpose of Dropout layers?**  
**A:** Dropout prevents overfitting by randomly deactivating neurons during training. This forces the network to learn robust features and not rely on specific neurons, improving generalization.

**Q4: Why BatchNormalization?**  
**A:** BatchNormalization normalizes layer inputs, stabilizing and accelerating training. It reduces internal covariate shift and allows higher learning rates.

**Q5: How do you handle class imbalance?**  
**A:** In FER-2013, some emotions (like disgust) have fewer samples. Solutions:
- Data augmentation
- Class weights in loss function
- Oversampling minority classes
- Using balanced datasets

**Q6: What is the difference between validation and test sets?**  
**A:** 
- **Validation Set**: Used during training to tune hyperparameters and prevent overfitting
- **Test Set**: Used only once after training to evaluate final model performance

**Q7: Why grayscale instead of RGB?**  
**A:** 
- FER-2013 dataset is grayscale
- Emotions are primarily conveyed through facial structure, not color
- Reduces computational complexity (1 channel vs 3)

**Q8: How would you deploy this model?**  
**A:** 
- **Web App**: Flask/Streamlit (current implementation)
- **Mobile**: TensorFlow Lite for Android/iOS
- **Cloud**: AWS/GCP with API endpoint
- **Edge Devices**: Raspberry Pi with optimized model

---

## 🚀 Future Improvements

### Model Enhancements
- [ ] **Transfer Learning**: Use pre-trained models (VGG16, ResNet)
- [ ] **Attention Mechanisms**: Focus on important facial regions
- [ ] **Ensemble Methods**: Combine multiple models
- [ ] **Model Compression**: Quantization for edge deployment

### Feature Additions
- [ ] **Multi-face Detection**: Track multiple faces simultaneously
- [ ] **Emotion History**: Track emotion changes over time
- [ ] **Gender & Age Detection**: Additional face attributes
- [ ] **Voice Analysis**: Combine with speech emotion recognition
- [ ] **Database Integration**: Store and analyze emotion trends
- [ ] **REST API**: Create API for external applications

### Dataset Improvements
- [ ] **Larger Dataset**: Use AffectNet, RAF-DB
- [ ] **Data Balancing**: Equal samples per emotion
- [ ] **Diverse Demographics**: Include different ages, ethnicities
- [ ] **In-the-Wild Images**: Real-world scenarios

### Performance Optimization
- [ ] **Model Pruning**: Reduce model size
- [ ] **GPU Acceleration**: Optimize for CUDA
- [ ] **Batch Processing**: Process multiple images efficiently
- [ ] **Caching**: Cache model predictions

---

## 📝 Notes

### Important Points for Viva/Interview

1. **Architecture Explanation**: Be ready to explain each layer's purpose
2. **Loss Function**: Why categorical cross-entropy for multi-class classification
3. **Optimizer Choice**: Why Adam over SGD (adaptive learning rates)
4. **Evaluation Metrics**: Accuracy, Precision, Recall, F1-Score, Confusion Matrix
5. **Overfitting Prevention**: Dropout, BatchNorm, Data Augmentation, Early Stopping
6. **Real-world Challenges**: Lighting, occlusion, pose variation, cultural differences

### Common Issues & Solutions

**Issue 1: Low Accuracy**
- Solution: Increase epochs, adjust learning rate, add more data, use transfer learning

**Issue 2: Webcam Not Working**
- Solution: Check camera permissions, try different camera index (`cv2.VideoCapture(1)`)

**Issue 3: Model Takes Too Long to Train**
- Solution: Reduce batch size, use GPU, decrease model complexity

**Issue 4: Out of Memory**
- Solution: Reduce batch size, use smaller model, enable mixed precision training

---

## 📚 References

- [FER-2013 Dataset Paper](https://arxiv.org/abs/1307.0414)
- [TensorFlow Documentation](https://www.tensorflow.org/api_docs)
- [OpenCV Face Detection](https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

## 👨‍💻 Author

**Komal**  
College ML Project - Face Emotion Detection  
Date: January 2026

---

## 📄 License

This project is open-source and available for educational purposes.

---

## 🙏 Acknowledgments

- FER-2013 dataset creators
- OpenCV community
- TensorFlow/Keras team
- Streamlit developers

---

## 📞 Contact

For questions or collaborations, feel free to reach out!

---

**Happy Coding! 🎭😊**
