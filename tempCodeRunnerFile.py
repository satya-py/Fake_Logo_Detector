def scan_barcode_qr(image_path):
#     try:
#         img = Image.open(image_path)
#         decoded_info = decode(img)
        
#         if decoded_info:
#             scanned_code = decoded_info[0].data.decode('utf-8')
#             print("✅ Scanned Code:", scanned_code)
#             return scanned_code
#         else:
#             print("❌ No barcode/QR code detected!")
#             return None
#     except Exception as e:
#         print("Error scanning barcode:", str(e))
#         return None