# Dataset Setup Guide

This guide will help you prepare the dataset for training the Face Emotion Detection model.

## 📥 Option 1: Download FER-2013 from Kaggle

### Step 1: Get the Dataset
1. Visit [FER-2013 Dataset on Kaggle](https://www.kaggle.com/datasets/msambare/fer2013)
2. Click "Download" (requires Kaggle account)
3. Extract the downloaded ZIP file

### Step 2: Organize the Dataset

The downloaded dataset should already be organized in the following structure:

```
fer2013/
├── train/
│   ├── angry/
│   ├── disgust/
│   ├── fear/
│   ├── happy/
│   ├── sad/
│   ├── surprise/
│   └── neutral/
└── test/
    ├── angry/
    ├── disgust/
    ├── fear/
    ├── happy/
    ├── sad/
    ├── surprise/
    └── neutral/
```

### Step 3: Copy to Project

Copy the `train` and `test` folders into the `dataset/` directory:

```
Face-Emotion-Detection/
└── dataset/
    ├── train/    (copy here)
    └── test/     (copy here)
```

**PowerShell Command:**
```powershell
# Assuming fer2013 is extracted in Downloads
Copy-Item -Path "$env:USERPROFILE\Downloads\fer2013\train\*" -Destination "dataset\train\" -Recurse
Copy-Item -Path "$env:USERPROFILE\Downloads\fer2013\test\*" -Destination "dataset\test\" -Recurse
```

---

## 📥 Option 2: Use FER-2013 CSV File

### Step 1: Download CSV
1. Download `fer2013.csv` from [Kaggle](https://www.kaggle.com/datasets/msambare/fer2013)
2. Place it in the project root directory

### Step 2: Modify Training Script
Uncomment the CSV loading code in `train_model.py`:

```python
# In train_model.py, line ~230, uncomment:
train_images, train_labels, test_images, test_labels = load_fer2013_csv('fer2013.csv')

# Comment out the directory loading:
# train_images, train_labels = load_data_from_directory(TRAIN_DIR)
# test_images, test_labels = load_data_from_directory(TEST_DIR)
```

---

## 📥 Option 3: Custom Dataset

If you want to use your own images:

### Step 1: Collect Images
Gather facial images for each emotion category (at least 100 per emotion).

### Step 2: Prepare Images
- Convert to grayscale
- Resize to 48×48 pixels
- Crop to show only the face

### Step 3: Organize
Create folders and distribute images:

```
dataset/
├── train/
│   ├── angry/       (80% of angry images)
│   ├── disgust/     (80% of disgust images)
│   ├── fear/        (80% of fear images)
│   ├── happy/       (80% of happy images)
│   ├── sad/         (80% of sad images)
│   ├── surprise/    (80% of surprise images)
│   └── neutral/     (80% of neutral images)
└── test/
    ├── angry/       (20% of angry images)
    ├── disgust/     (20% of disgust images)
    ├── fear/        (20% of fear images)
    ├── happy/       (20% of happy images)
    ├── sad/         (20% of sad images)
    ├── surprise/    (20% of surprise images)
    └── neutral/     (20% of neutral images)
```

---

## ✅ Verify Dataset

After setup, verify your dataset structure:

**PowerShell:**
```powershell
# Count images in train folder
Get-ChildItem -Path "dataset\train" -Recurse -File | Measure-Object | Select-Object Count

# Count images in test folder
Get-ChildItem -Path "dataset\test" -Recurse -File | Measure-Object | Select-Object Count

# List emotion folders
Get-ChildItem -Path "dataset\train" -Directory
```

**Expected Output:**
```
Train images: ~28,000
Test images: ~7,000
Folders: angry, disgust, fear, happy, sad, surprise, neutral
```

---

## 📊 Dataset Statistics

### FER-2013 Distribution

| Emotion | Train | Test | Total |
|---------|-------|------|-------|
| Angry | 3,995 | 958 | 4,953 |
| Disgust | 436 | 111 | 547 |
| Fear | 4,097 | 1,024 | 5,121 |
| Happy | 7,215 | 1,774 | 8,989 |
| Sad | 4,830 | 1,247 | 6,077 |
| Surprise | 3,171 | 831 | 4,002 |
| Neutral | 4,965 | 1,233 | 6,198 |
| **Total** | **28,709** | **7,178** | **35,887** |

---

## 🚨 Troubleshooting

### Issue: "No module named 'kaggle'"
```bash
pip install kaggle
```

### Issue: "Permission denied" when copying
Run PowerShell as Administrator

### Issue: Images not loading
- Ensure images are in JPG, PNG, or JPEG format
- Check image file sizes (should be small, < 50KB each)
- Verify folder names match exactly (lowercase)

---

## 🎓 Tips for Best Results

1. **Balanced Dataset**: Try to have similar number of images per emotion
2. **High Quality**: Use clear, well-lit facial images
3. **Diversity**: Include different ages, genders, ethnicities
4. **Preprocessing**: Images should show only faces (use face detection)
5. **Augmentation**: Training script already includes data augmentation

---

## 📚 Additional Resources

- [FER-2013 Paper](https://arxiv.org/abs/1307.0414)
- [Kaggle Dataset](https://www.kaggle.com/datasets/msambare/fer2013)
- [Alternative: AffectNet](http://mohammadmahoor.com/affectnet/)
- [Alternative: RAF-DB](http://www.whdeng.cn/RAF/model1.html)

---

Once your dataset is ready, run:
```bash
python train_model.py
```

Good luck! 🚀
