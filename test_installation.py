"""
Installation Verification Script
=================================
Test script to verify that all components are working correctly.

Run this after setup to ensure everything is installed properly.

Author: Komal
Date: January 2026
"""

import sys

def test_imports():
    """Test if all required packages can be imported."""
    print("\n" + "="*70)
    print(" TESTING PACKAGE IMPORTS ".center(70))
    print("="*70 + "\n")
    
    tests = [
        ("TensorFlow", "import tensorflow as tf; print(f'Version: {tf.__version__}')"),
        ("Keras", "import keras; print(f'Version: {keras.__version__}')"),
        ("OpenCV", "import cv2; print(f'Version: {cv2.__version__}')"),
        ("NumPy", "import numpy as np; print(f'Version: {np.__version__}')"),
        ("Pandas", "import pandas as pd; print(f'Version: {pd.__version__}')"),
        ("Matplotlib", "import matplotlib; print(f'Version: {matplotlib.__version__}')"),
        ("Streamlit", "import streamlit as st; print(f'Version: {st.__version__}')"),
        ("PIL", "from PIL import Image; print(f'Version: {Image.__version__}')"),
        ("SciPy", "import scipy; print(f'Version: {scipy.__version__}')"),
    ]
    
    passed = 0
    failed = 0
    
    for name, code in tests:
        try:
            exec(code)
            print(f"✓ {name:<15} - OK")
            passed += 1
        except Exception as e:
            print(f"❌ {name:<15} - FAILED: {str(e)[:40]}")
            failed += 1
    
    print(f"\n{'='*70}")
    print(f"Passed: {passed}/{len(tests)} | Failed: {failed}/{len(tests)}")
    print(f"{'='*70}\n")
    
    return failed == 0


def test_opencv_camera():
    """Test if OpenCV can access the camera."""
    print("\n" + "="*70)
    print(" TESTING CAMERA ACCESS ".center(70))
    print("="*70 + "\n")
    
    try:
        import cv2
        
        print("Attempting to access camera...")
        cap = cv2.VideoCapture(0)
        
        if cap.isOpened():
            print("✓ Camera access successful")
            
            # Try to read a frame
            ret, frame = cap.read()
            if ret:
                print(f"✓ Frame captured successfully (Shape: {frame.shape})")
            else:
                print("⚠️  Warning: Could not read frame from camera")
            
            cap.release()
            return True
        else:
            print("❌ Could not open camera")
            print("   This is normal if no camera is available")
            return True  # Not a critical error
    except Exception as e:
        print(f"❌ Error testing camera: {e}")
        return False


def test_file_structure():
    """Test if project structure is correct."""
    print("\n" + "="*70)
    print(" TESTING PROJECT STRUCTURE ".center(70))
    print("="*70 + "\n")
    
    import os
    
    required_files = [
        "train_model.py",
        "detect_emotion.py",
        "app.py",
        "requirements.txt",
        "README.md",
        "setup.py",
        "download_cascade.py",
    ]
    
    required_dirs = [
        "dataset",
        "dataset/train",
        "dataset/test",
        "model",
    ]
    
    all_good = True
    
    print("Checking files:")
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"❌ {file} - MISSING")
            all_good = False
    
    print("\nChecking directories:")
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✓ {dir_path}/")
        else:
            print(f"❌ {dir_path}/ - MISSING")
            all_good = False
    
    print()
    return all_good


def test_haar_cascade():
    """Test if Haar Cascade file exists or can be downloaded."""
    print("\n" + "="*70)
    print(" TESTING HAAR CASCADE ".center(70))
    print("="*70 + "\n")
    
    import os
    
    cascade_path = "haarcascade_frontalface_default.xml"
    
    if os.path.exists(cascade_path):
        print(f"✓ Haar Cascade found at: {cascade_path}")
        
        # Test loading
        try:
            import cv2
            cascade = cv2.CascadeClassifier(cascade_path)
            if not cascade.empty():
                print("✓ Haar Cascade loaded successfully")
                return True
            else:
                print("❌ Haar Cascade file is corrupted")
                return False
        except Exception as e:
            print(f"❌ Error loading Haar Cascade: {e}")
            return False
    else:
        print(f"⚠️  Haar Cascade not found at: {cascade_path}")
        print("   Run: python download_cascade.py")
        return False


def test_tensorflow_gpu():
    """Test if TensorFlow can access GPU (optional)."""
    print("\n" + "="*70)
    print(" TESTING GPU AVAILABILITY (OPTIONAL) ".center(70))
    print("="*70 + "\n")
    
    try:
        import tensorflow as tf
        
        gpus = tf.config.list_physical_devices('GPU')
        
        if gpus:
            print(f"✓ GPU(s) available: {len(gpus)}")
            for gpu in gpus:
                print(f"  - {gpu.name}")
        else:
            print("ℹ️  No GPU detected - will use CPU")
            print("   (This is fine, just slower for training)")
        
        return True
    except Exception as e:
        print(f"⚠️  Error checking GPU: {e}")
        return True  # Not critical


def test_model_creation():
    """Test if model can be created."""
    print("\n" + "="*70)
    print(" TESTING MODEL CREATION ".center(70))
    print("="*70 + "\n")
    
    try:
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import Conv2D, Dense, Flatten, MaxPooling2D
        
        print("Creating a simple test model...")
        
        model = Sequential([
            Conv2D(32, (3, 3), activation='relu', input_shape=(48, 48, 1)),
            MaxPooling2D((2, 2)),
            Flatten(),
            Dense(7, activation='softmax')
        ])
        
        model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
        
        print("✓ Model created successfully")
        print(f"✓ Total parameters: {model.count_params():,}")
        
        return True
    except Exception as e:
        print(f"❌ Error creating model: {e}")
        return False


def main():
    """Run all tests."""
    print("\n" + "="*70)
    print(" FACE EMOTION DETECTION - VERIFICATION TESTS ".center(70))
    print("="*70)
    
    results = {
        "Package Imports": test_imports(),
        "File Structure": test_file_structure(),
        "Haar Cascade": test_haar_cascade(),
        "Model Creation": test_model_creation(),
        "Camera Access": test_opencv_camera(),
        "GPU Availability": test_tensorflow_gpu(),
    }
    
    # Summary
    print("\n" + "="*70)
    print(" TEST SUMMARY ".center(70))
    print("="*70 + "\n")
    
    for test_name, passed in results.items():
        status = "✓ PASSED" if passed else "❌ FAILED"
        print(f"{test_name:<25} {status}")
    
    total = len(results)
    passed_count = sum(results.values())
    
    print(f"\n{'='*70}")
    print(f" Overall: {passed_count}/{total} tests passed ".center(70))
    print("="*70 + "\n")
    
    if passed_count == total:
        print("🎉 All tests passed! Your setup is complete.")
        print("\nNext steps:")
        print("  1. Prepare dataset (see DATASET_SETUP.md)")
        print("  2. Run: python train_model.py")
        print("  3. Run: python detect_emotion.py --mode webcam")
    else:
        print("⚠️  Some tests failed. Please review the errors above.")
        print("\nCommon fixes:")
        print("  - Run: pip install -r requirements.txt")
        print("  - Run: python download_cascade.py")
        print("  - Check Python version (3.8+)")
    
    print("\n" + "="*70 + "\n")
    
    return passed_count == total


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Tests interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
