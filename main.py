import cv2
import requests
import json
from pyzbar.pyzbar import decode
from PIL import Image
from textblob import TextBlob

# Function 1: Scan Barcode or QR Code
def scan_barcode_qr(image_path):
    img = Image.open(image_path)
    decoded_info = decode(img)
    
    if decoded_info:
        print("Scanned Code:", decoded_info[0].data.decode('utf-8'))
        return decoded_info[0].data.decode('utf-8')
    else:
        print("No barcode/QR code detected!")
        return None

# Function 2: Check Serial Number with API (Example)
def check_serial_number(serial_number):
    api_url = f"https://fakeproductapi.com/verify?serial={serial_number}"  # Replace with real API
    response = requests.get(api_url)
    
    if response.status_code == 200:
        data = response.json()
        if data.get("valid"):
            print("✅ Serial Number is VALID!")
        else:
            print("❌ Serial Number is FAKE!")
    else:
        print("Error checking serial number!")

# Function 3: Check Product Logo with OpenCV
def check_logo(image_path, logo_template):
    img = cv2.imread(image_path, 0)
    logo = cv2.imread(logo_template, 0)

    res = cv2.matchTemplate(img, logo, cv2.TM_CCOEFF_NORMED)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

    if max_val > 0.7:  # Adjust threshold if needed
        print("✅ Logo Match Found! Product is REAL.")
    else:
        print("❌ No Logo Match. Product might be FAKE!")

# Function 4: Analyze Customer Reviews for Fake Detection (NLP)
def analyze_reviews(reviews):
    blob = TextBlob(reviews)
    sentiment = blob.sentiment.polarity

    if sentiment < -0.2:
        print("❌ Warning: Many Negative Reviews! Product might be FAKE.")
    else:
        print("✅ Reviews are mostly positive.")

# Example Usage
if __name__ == "__main__":
    # Scan Barcode
    scanned_code = scan_barcode_qr("product_qr.jpg")

    # Check Serial Number
    if scanned_code:
        check_serial_number(scanned_code)

    # Check Product Logo
    check_logo("product_image.jpg", "brand_logo.jpg")

    # Analyze Customer Reviews
    fake_review_text = "This product is terrible! The quality is so bad. I got scammed."
    analyze_reviews(fake_review_text)
