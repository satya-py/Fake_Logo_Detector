import cv2
import requests
import json
from pyzbar.pyzbar import decode
from PIL import Image
from textblob import TextBlob

def scan_barcode_qr(image_path):
    try:
        img = cv2.imread(image_path)
        detector = cv2.QRCodeDetector()
        data, _, _ = detector.detectAndDecode(img)
        
        if data:
            print("✅ Scanned Code:", data)
            return data
        else:
            print("❌ No QR code detected!")
            return None
    except Exception as e:
        print("Error scanning QR code:", str(e))
        return None

# Function 2: Mock API Check for Serial Number
def check_serial_number(serial_number):
    try:
        # Mock API response for demonstration
        mock_valid_serials = ["123456789", "ABCDEFGHI"]
        
        if serial_number in mock_valid_serials:
            print("✅ Serial Number is VALID!")
            return True
        else:
            print("❌ Serial Number is FAKE!")
            return False
    except Exception as e:
        print("API Error:", str(e))
        return False

# Function 3: Check Product Logo with OpenCV
def check_logo(image_path, logo_template):
    try:
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        logo = cv2.imread(logo_template, cv2.IMREAD_GRAYSCALE)

        if img is None or logo is None:
            print("⚠️ Error loading images. Check paths!")
            return

        # Ensure logo is smaller than product image
        if logo.shape[0] > img.shape[0] or logo.shape[1] > img.shape[1]:
            print("⚠️ Logo template is larger than product image!")
            return

        res = cv2.matchTemplate(img, logo, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, _ = cv2.minMaxLoc(res)

        print(f"Similarity Score: {max_val:.2f}")
        if max_val > 0.6:  # Adjusted threshold
            print("✅ Logo Match Found! Product is REAL.")
        else:
            print("❌ No Logo Match. Product might be FAKE!")
    except Exception as e:
        print("Error in logo matching:", str(e))

# Function 4: Analyze Customer Reviews
def analyze_reviews(reviews):
    try:
        blob = TextBlob(reviews)
        sentiment = blob.sentiment.polarity

        if sentiment < -0.2:
            print("❌ Warning: Many Negative Reviews! Product might be FAKE.")
        else:
            print("✅ Reviews are mostly positive.")
    except Exception as e:
        print("Error analyzing reviews:", str(e))

# Example Usage
if __name__ == "__main__":
    print("\n🔍 Fake Product Detection System\n")

    # Scan Barcode/QR
    image_path = r"product_image.jpg"  # Update with your actual image path
    scanned_code = scan_barcode_qr(image_path)

    # Check Serial Number
    if scanned_code:
        check_serial_number(scanned_code)
    else:
        print("⚠️ Skipping serial number check - no code scanned")

    # Check Product Logo
    product_image = r"product_image.jpg"  # Update with your product image
    brand_logo = r"brand_logo.jpg"       # Update with your brand logo
    check_logo(product_image, brand_logo)

    # Analyze Customer Reviews
    reviews = [
        "This product is terrible! The quality is bad. Scam!",
        "Excellent product, genuine quality!",
        "Works as advertised, very satisfied."
    ]
    analyze_reviews(" ".join(reviews))