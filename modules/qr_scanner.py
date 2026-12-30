
import cv2
import numpy as np
from PIL import Image


def scan_qr(image):

    """
    Scan and decode information from a QR code image.
    """

    # Convert PIL image to NumPy array
    image_array = np.array(image.convert("RGB"))

    # Convert RGB to BGR for OpenCV
    image_bgr = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2BGR
    )

    # Create QR detector
    detector = cv2.QRCodeDetector()

    # Detect and decode QR
    data, points, straight_qrcode = detector.detectAndDecode(
        image_bgr
    )

    if data:

        return {
            "success": True,
            "data": data,
            "message": "QR Code detected successfully!"
        }

    return {
        "success": False,
        "data": None,
        "message": "No readable QR Code found."
    }
