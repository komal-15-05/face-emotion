# 🔧 TROUBLESHOOTING GUIDE

## Common Installation and Runtime Errors

---

## ❌ **Issue 1: "ModuleNotFoundError: No module named 'tensorflow'"**

### Problem
Dependencies are not installed or virtual environment is not activated.

### Solution

**Option A: Quick Fix (Recommended)**
```powershell
# 1. Activate virtual environment
venv\Scripts\activate

# 2. Upgrade pip
python -m pip install --upgrade pip

# 3. Install dependencies
pip install -r requirements.txt
```

**Option B: Use Batch Script**
```powershell
# Simply run the installation script
install_dependencies.bat
```

**Option C: Manual Installation**
```powershell
# Activate venv
venv\Scripts\activate

# Install each package
pip install tensorflow==2.15.0
pip install keras==2.15.0
pip install opencv-python==4.8.1.78
pip install streamlit==1.29.0
pip install numpy pandas matplotlib scipy pillow
```

---

## ❌ **Issue 2: "streamlit is not recognized"**

### Problem
Streamlit is not installed or virtual environment is not activated.

### Solution
```powershell
# 1. Activate virtual environment
venv\Scripts\activate

# 2. Install streamlit
pip install streamlit

# 3. Run app
streamlit run app.py
```

---

## ❌ **Issue 3: pip install returns "non-zero exit status 1"**

### Problem
pip upgrade fails when run directly.

### Solution
Use `python -m pip` instead:
```powershell
# Always use this format
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

## ❌ **Issue 4: "Permission Denied" during installation**

### Problem
Insufficient permissions to install packages.

### Solution

**Windows:**
```powershell
# Run PowerShell as Administrator
# Right-click PowerShell → "Run as Administrator"
# Then run installation commands
```

**Alternative:**
```powershell
# Install in user directory
pip install --user -r requirements.txt
```

---

## ❌ **Issue 5: "Could not find a version that satisfies the requirement"**

### Problem
Package version not compatible with your Python version.

### Solution

**Check Python Version:**
```powershell
python --version
# Should be 3.8 or higher
```

**Use Compatible Versions:**
```powershell
# Install latest compatible versions
pip install tensorflow keras opencv-python streamlit numpy pandas matplotlib
```

---

## ❌ **Issue 6: Virtual Environment Not Activating**

### Problem
PowerShell execution policy blocking script execution.

### Solution
```powershell
# Check execution policy
Get-ExecutionPolicy

# If Restricted, change it temporarily
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate
venv\Scripts\activate
```

---

## ❌ **Issue 7: "No module named 'cv2'" (OpenCV)**

### Problem
OpenCV not installed properly.

### Solution
```powershell
# Uninstall any existing opencv
pip uninstall opencv-python opencv-contrib-python

# Reinstall
pip install opencv-python==4.8.1.78
pip install opencv-contrib-python==4.8.1.78
```

---

## ❌ **Issue 8: TensorFlow Installation Fails**

### Problem
TensorFlow installation error (common on Windows).

### Solution

**For Windows:**
```powershell
# Install Microsoft Visual C++ Redistributable first
# Download from: https://aka.ms/vs/17/release/vc_redist.x64.exe

# Then install TensorFlow
pip install tensorflow==2.15.0
```

**Alternative (CPU-only, smaller):**
```powershell
pip install tensorflow-cpu==2.15.0
```

---

## ❌ **Issue 9: "Dataset folder empty" when training**

### Problem
Dataset not downloaded or not in correct location.

### Solution
See [DATASET_SETUP.md](DATASET_SETUP.md)

**Quick Check:**
```powershell
# List train folder contents
Get-ChildItem -Path "dataset\train" -Directory

# Should show: angry, disgust, fear, happy, sad, surprise, neutral
```

---

## ❌ **Issue 10: Webcam not working**

### Problem
Camera permissions or camera index incorrect.

### Solution

**Check Camera Permissions:**
- Windows Settings → Privacy → Camera → Allow apps to access camera

**Try Different Camera Index:**
Edit `detect_emotion.py` or `app.py`:
```python
# Change from:
cap = cv2.VideoCapture(0)

# To:
cap = cv2.VideoCapture(1)  # Try 1, 2, etc.
```

**Test Camera:**
```powershell
# Run simple test
python -c "import cv2; cap = cv2.VideoCapture(0); print('Camera OK' if cap.isOpened() else 'Camera Failed')"
```

---

## ❌ **Issue 11: "Out of Memory" during training**

### Problem
Not enough RAM or batch size too large.

### Solution

Edit `train_model.py`:
```python
# Reduce batch size (line ~29)
BATCH_SIZE = 32  # Change from 64 to 32
```

**Or use GPU:**
```powershell
# Check GPU availability
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

---

## ❌ **Issue 12: Streamlit won't start / Port already in use**

### Problem
Port 8501 already in use.

### Solution
```powershell
# Use different port
streamlit run app.py --server.port 8502

# Or find and kill process using port 8501
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

---

## ❌ **Issue 13: "Haar Cascade file not found"**

### Problem
Haar Cascade XML not downloaded.

### Solution
```powershell
# Run download script
python download_cascade.py

# Or download manually
# URL: https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml
# Save as: haarcascade_frontalface_default.xml
```

---

## ❌ **Issue 14: Model training too slow**

### Problem
Training on CPU is slow.

### Solution

**Speed up training:**
1. Reduce epochs (line ~28 in train_model.py):
   ```python
   EPOCHS = 25  # Instead of 50
   ```

2. Reduce batch size:
   ```python
   BATCH_SIZE = 32  # Instead of 64
   ```

3. Use smaller dataset (reduce images per category)

4. Install GPU-enabled TensorFlow:
   ```powershell
   pip install tensorflow-gpu==2.15.0
   ```

---

## ❌ **Issue 15: Import errors after installation**

### Problem
Mixed installations between system and venv.

### Solution
```powershell
# Clean reinstall
deactivate  # If in venv

# Remove venv
rmdir /s /q venv

# Recreate
python -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🔍 **Diagnostic Commands**

### Check Installation Status
```powershell
# Python version
python --version

# Pip version
pip --version

# Installed packages
pip list

# Specific package
pip show tensorflow

# Virtual environment active?
where python
# Should show path inside venv folder
```

### Verify Project Structure
```powershell
# List all files
tree /F

# Check dataset
Get-ChildItem -Path "dataset" -Recurse -Directory

# Check model folder
Get-ChildItem -Path "model"
```

---

## ✅ **Complete Fresh Install Steps**

If nothing works, start fresh:

```powershell
# 1. Clean slate
Remove-Item -Recurse -Force venv -ErrorAction SilentlyContinue

# 2. Create new venv
python -m venv venv

# 3. Activate
venv\Scripts\activate

# 4. Upgrade pip
python -m pip install --upgrade pip

# 5. Install dependencies
pip install -r requirements.txt

# 6. Verify
python test_installation.py

# 7. Download cascade
python download_cascade.py
```

---

## 🆘 **Still Having Issues?**

### Run Verification Test
```powershell
python test_installation.py
```

This will identify exactly what's wrong.

### Check Logs
Look for error messages and search for the specific error in this guide.

### System Requirements
- ✅ Python 3.8+ (check: `python --version`)
- ✅ 4GB+ RAM (8GB recommended)
- ✅ 2GB free disk space
- ✅ Internet connection (for downloads)
- ✅ Webcam (for real-time detection)

---

## 📞 **Quick Reference Commands**

```powershell
# Activate venv (ALWAYS DO THIS FIRST)
venv\Scripts\activate

# Install all dependencies
pip install -r requirements.txt

# Test installation
python test_installation.py

# Download cascade
python download_cascade.py

# Train model
python train_model.py

# Webcam detection
python detect_emotion.py --mode webcam

# Web app
streamlit run app.py
```

---

## 💡 **Pro Tips**

1. **Always activate venv first** before running any command
2. Use `python -m pip` instead of just `pip` for reliability
3. Check `python --version` matches your expectations
4. Read error messages carefully - they often tell you exactly what's wrong
5. Try `python test_installation.py` to diagnose issues

---

**Most common fix:** Just activate the virtual environment!
```powershell
venv\Scripts\activate
```

Then all your commands will work. 🚀
