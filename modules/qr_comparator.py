
import numpy as np

def compare_matrices(matrix1, matrix2):

    rows1, cols1 = matrix1.shape
    rows2, cols2 = matrix2.shape

    result = {
        "matrix1_dimensions": (rows1, cols1),
        "matrix2_dimensions": (rows2, cols2),
        "same_dimensions": matrix1.shape == matrix2.shape
    }

    # Count black and white modules

    result["matrix1_black"] = int(np.sum(matrix1 == 1))
    result["matrix1_white"] = int(np.sum(matrix1 == 0))

    result["matrix2_black"] = int(np.sum(matrix2 == 1))
    result["matrix2_white"] = int(np.sum(matrix2 == 0))

    # Compare module positions only if dimensions match

    if result["same_dimensions"]:

        matching = int(np.sum(matrix1 == matrix2))
        different = int(np.sum(matrix1 != matrix2))

        total = matrix1.size

        result["matching_modules"] = matching
        result["different_modules"] = different

        result["similarity_percentage"] = round(
            (matching / total) * 100, 2
        )

    else:

        result["matching_modules"] = None
        result["different_modules"] = None
        result["similarity_percentage"] = None

    return result