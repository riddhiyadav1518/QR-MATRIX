
import qrcode
from pathlib import Path
from qrcode.constants import ERROR_CORRECT_M


# Folder where generated QR codes will be stored
OUTPUT_FOLDER = Path("generated_qr")
OUTPUT_FOLDER.mkdir(exist_ok=True)


def generate_qr(data, filename="generated_qr.png"):
    """
    Generate a QR code from the given information.

    Parameters:
        data: Text, URL or student information.
        filename: Name of the generated QR image.

    Returns:
        QR image and saved image path.
    """

    if not data or not data.strip():
        raise ValueError("Please enter some information.")

    # Create QR code object
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_M,
        box_size=10,
        border=4
    )

    # Add information
    qr.add_data(data)
    qr.make(fit=True)

    # Generate QR image
    qr_image = qr.make_image(
        fill_color="black",
        back_color="white"
    ).convert("RGB")

    # Save QR image
    file_path = OUTPUT_FOLDER / filename
    qr_image.save(file_path)

    return qr_image, file_path


def generate_student_data(name, roll_number, course, college):
    """
    Format student details into readable text.
    """

    student_data = f"""
Student Name: {name}
Roll Number: {roll_number}
Course: {course}
College: {college}
"""

    return student_data.strip()
