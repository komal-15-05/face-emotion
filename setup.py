"""
Project Setup Script
====================
Automated setup script for Face Emotion Detection project.

This script will:
1. Check Python version
2. Create virtual environment
3. Install dependencies
4. Download Haar Cascade
5. Verify installation

Author: Komal
Date: January 2026
"""

import sys
import os
import subprocess
import platform

def print_header(title):
    """Print formatted header."""
    print("\n" + "="*70)
    print(f" {title} ".center(70))
    print("="*70 + "\n")


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    print_header("Checking Python Version")
    
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8 or higher is required")
        print("Please upgrade Python and try again")
        return False
    
    print("✓ Python version is compatible")
    return True


def create_virtual_environment():
    """Create a virtual environment."""
    print_header("Creating Virtual Environment")
    
    venv_path = "venv"
    
    if os.path.exists(venv_path):
        print(f"Virtual environment already exists at: {venv_path}")
        recreate = input("Do you want to recreate it? (y/n): ").strip().lower()
        if recreate != 'y':
            print("Skipping virtual environment creation")
            return True
        print("Removing existing virtual environment...")
        if platform.system() == "Windows":
            subprocess.run(["rmdir", "/s", "/q", venv_path], shell=True)
        else:
            subprocess.run(["rm", "-rf", venv_path])
    
    print("Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", venv_path], check=True)
        print(f"✓ Virtual environment created at: {venv_path}")
        print()
        print("To activate the virtual environment:")
        if platform.system() == "Windows":
            print(f"  {venv_path}\\Scripts\\activate")
        else:
            print(f"  source {venv_path}/bin/activate")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error creating virtual environment: {e}")
        return False


def install_dependencies():
    """Install project dependencies."""
    print_header("Installing Dependencies")
    
    if not os.path.exists("requirements.txt"):
        print("❌ Error: requirements.txt not found")
        return False
    
    print("Installing packages from requirements.txt...")
    print("This may take several minutes...\n")
    
    try:
        # Determine pip path based on OS
        if platform.system() == "Windows":
            pip_path = os.path.join("venv", "Scripts", "pip.exe")
        else:
            pip_path = os.path.join("venv", "bin", "pip")
        
        # If venv pip doesn't exist, use system pip
        if not os.path.exists(pip_path):
            pip_path = "pip"
        
        # Determine python path
        if platform.system() == "Windows":
            python_path = os.path.join("venv", "Scripts", "python.exe")
        else:
            python_path = os.path.join("venv", "bin", "python")
        
        if not os.path.exists(python_path):
            python_path = sys.executable
        
        # Upgrade pip using python -m pip (more reliable)
        print("Upgrading pip...")
        subprocess.run([python_path, "-m", "pip", "install", "--upgrade", "pip"], check=False)
        
        # Install requirements
        subprocess.run([python_path, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        
        print("\n✓ All dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error installing dependencies: {e}")
        return False


def download_haar_cascade():
    """Download Haar Cascade file."""
    print_header("Downloading Haar Cascade")
    
    cascade_path = "haarcascade_frontalface_default.xml"
    
    if os.path.exists(cascade_path):
        print(f"✓ Haar Cascade already exists at: {cascade_path}")
        return True
    
    try:
        import urllib.request
        
        url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
        
        print("Downloading Haar Cascade from OpenCV repository...")
        urllib.request.urlretrieve(url, cascade_path)
        
        if os.path.exists(cascade_path):
            print(f"✓ Haar Cascade downloaded successfully")
            return True
        else:
            print("❌ Error: File not found after download")
            return False
    except Exception as e:
        print(f"❌ Error downloading Haar Cascade: {e}")
        return False


def verify_installation():
    """Verify that all packages are installed correctly."""
    print_header("Verifying Installation")
    
    packages = [
        ("TensorFlow", "tensorflow"),
        ("Keras", "keras"),
        ("OpenCV", "cv2"),
        ("NumPy", "numpy"),
        ("Pandas", "pandas"),
        ("Matplotlib", "matplotlib"),
        ("Streamlit", "streamlit"),
        ("PIL", "PIL"),
        ("SciPy", "scipy")
    ]
    
    all_installed = True
    
    for name, module in packages:
        try:
            __import__(module)
            print(f"✓ {name:<15} - Installed")
        except ImportError:
            print(f"❌ {name:<15} - NOT INSTALLED")
            all_installed = False
    
    print()
    
    if all_installed:
        print("✓ All packages are installed correctly!")
        return True
    else:
        print("❌ Some packages are missing")
        print("Run: pip install -r requirements.txt")
        return False


def create_directories():
    """Create necessary project directories."""
    print_header("Creating Project Directories")
    
    directories = [
        "dataset/train",
        "dataset/test",
        "model"
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created: {directory}")
        else:
            print(f"  Exists: {directory}")


def print_next_steps():
    """Print next steps for the user."""
    print_header("Setup Complete! 🎉")
    
    print("Next steps:\n")
    
    print("1️⃣  Activate Virtual Environment:")
    if platform.system() == "Windows":
        print("   venv\\Scripts\\activate\n")
    else:
        print("   source venv/bin/activate\n")
    
    print("2️⃣  Prepare Dataset:")
    print("   - Download FER-2013 from Kaggle")
    print("   - See DATASET_SETUP.md for detailed instructions")
    print("   - Place images in dataset/train and dataset/test\n")
    
    print("3️⃣  Train the Model:")
    print("   python train_model.py\n")
    
    print("4️⃣  Test Detection:")
    print("   python detect_emotion.py --mode webcam\n")
    
    print("5️⃣  Run Web App:")
    print("   streamlit run app.py\n")
    
    print("📚 Documentation:")
    print("   - README.md - Complete project documentation")
    print("   - DATASET_SETUP.md - Dataset preparation guide")
    
    print("\n" + "="*70 + "\n")


def main():
    """Main setup function."""
    print("\n" + "="*70)
    print(" FACE EMOTION DETECTION - PROJECT SETUP ".center(70))
    print("="*70)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Ask about virtual environment
    print_header("Virtual Environment Setup")
    create_venv = input("Do you want to create a virtual environment? (recommended) (y/n): ").strip().lower()
    
    if create_venv == 'y':
        if not create_virtual_environment():
            print("\n⚠️  Continuing without virtual environment...")
    
    # Ask about dependency installation
    print_header("Dependency Installation")
    install_deps = input("Do you want to install dependencies now? (y/n): ").strip().lower()
    
    if install_deps == 'y':
        if not install_dependencies():
            print("\n❌ Setup incomplete due to installation errors")
            sys.exit(1)
        
        # Verify installation
        verify_installation()
    
    # Download Haar Cascade
    download_haar_cascade()
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        sys.exit(1)
