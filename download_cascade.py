"""
Haar Cascade Downloader
========================
Utility script to download Haar Cascade XML file for face detection.

Run this script before running detection if the cascade file is missing.

Author: Komal
Date: January 2026
"""

import urllib.request
import os

CASCADE_URL = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_frontalface_default.xml"
CASCADE_PATH = "haarcascade_frontalface_default.xml"


def download_haar_cascade():
    """
    Download Haar Cascade XML file from OpenCV GitHub repository.
    """
    print("="*70)
    print(" HAAR CASCADE DOWNLOADER ".center(70))
    print("="*70)
    print()
    
    # Check if file already exists
    if os.path.exists(CASCADE_PATH):
        print(f"✓ Haar Cascade already exists at: {CASCADE_PATH}")
        overwrite = input("\nDo you want to re-download? (y/n): ").strip().lower()
        if overwrite != 'y':
            print("\nSkipping download.")
            return
        print("\nRe-downloading...")
    
    try:
        print(f"Downloading Haar Cascade from OpenCV repository...")
        print(f"URL: {CASCADE_URL}")
        print()
        
        # Download file
        urllib.request.urlretrieve(CASCADE_URL, CASCADE_PATH)
        
        # Verify download
        if os.path.exists(CASCADE_PATH):
            file_size = os.path.getsize(CASCADE_PATH)
            print(f"✓ Download successful!")
            print(f"✓ File saved to: {CASCADE_PATH}")
            print(f"✓ File size: {file_size / 1024:.2f} KB")
        else:
            print("❌ Error: File not found after download")
            
    except Exception as e:
        print(f"❌ Error downloading Haar Cascade: {e}")
        print()
        print("Manual download instructions:")
        print("1. Visit: " + CASCADE_URL)
        print(f"2. Save the file as: {CASCADE_PATH}")
        print("3. Place it in the project root directory")
    
    print()
    print("="*70)


if __name__ == "__main__":
    download_haar_cascade()
