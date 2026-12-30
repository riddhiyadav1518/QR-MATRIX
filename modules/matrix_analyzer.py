
import numpy as np


def convert_to_binary_matrix(qr_image):

    # Convert image to grayscale
    image = qr_image.convert("L")

    image_array = np.array(image)

    # Each QR module is 10 x 10 pixels
    module_size = 10

    # Calculate number of modules
    total_rows = image_array.shape[0] // module_size
    total_cols = image_array.shape[1] // module_size

    # Sample the centre of every module
    binary_matrix = np.zeros(
        (total_rows, total_cols),
        dtype=int
    )

    for row in range(total_rows):
        for col in range(total_cols):

            block = image_array[
                row * module_size:(row + 1) * module_size,
                col * module_size:(col + 1) * module_size
            ]

            average = np.mean(block)

            binary_matrix[row, col] = (
                1 if average < 128 else 0
            )

    # Remove the four-module quiet zone
    binary_matrix = binary_matrix[4:-4, 4:-4]

    return binary_matrix


def analyze_matrix(binary_matrix):

    rows, columns = binary_matrix.shape

    total_modules = binary_matrix.size

    black_modules = int(np.sum(binary_matrix == 1))
    white_modules = int(np.sum(binary_matrix == 0))

    return {
        "rows": rows,
        "columns": columns,
        "total_modules": total_modules,
        "black_modules": black_modules,
        "white_modules": white_modules,
        "black_percentage": round(
            black_modules / total_modules * 100, 2
        ),
        "white_percentage": round(
            white_modules / total_modules * 100, 2
        )
    }


def verify_matrix(binary_matrix):

    total = binary_matrix.size

    black = int(np.count_nonzero(binary_matrix == 1))
    white = int(np.count_nonzero(binary_matrix == 0))

    return {
        "Total count correct": total == black + white,
        "Only binary values present": np.isin(
            binary_matrix, [0, 1]
        ).all(),
        "Matrix is two-dimensional": binary_matrix.ndim == 2
    }
