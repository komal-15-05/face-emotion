# ✅ INSTALLATION CHECKLIST

Follow these steps **in order** to set up your Face Emotion Detection system.

---

## 📋 **Step-by-Step Setup**

### ✅ **Step 1: Verify Python**
```powershell
python --version
```
**Expected:** Python 3.8 or higher (you have 3.12.2 ✓)

---

### ✅ **Step 2: Activate Virtual Environment**
```powershell
venv\Scripts\activate
```
**Expected:** `(venv)` appears before your prompt

**Your prompt should look like:**
```
(venv) PS C:\Users\komal\OneDrive\Desktop\face emotion>
```

---

### ✅ **Step 3: Upgrade pip**
```powershell
python -m pip install --upgrade pip
```
**Expected:** "Successfully installed pip-25.3"

---

### ✅ **Step 4: Install Dependencies**
```powershell
pip install -r requirements.txt
```
**Expected:** ~10 packages installed (takes 5-10 minutes)

---

### ✅ **Step 5: Verify Installation**
```powershell
python test_installation.py
```
**Expected:** All tests pass ✓

---

## 🚀 **Run These Commands Now:**

```powershell
# Step 1: Activate venv
venv\Scripts\activate

# Step 2: Install dependencies  
python -m pip install --upgrade pip
pip install -r requirements.txt

# Step 3: Verify
python test_installation.py
```

**Then you're ready to go!** 🎉
