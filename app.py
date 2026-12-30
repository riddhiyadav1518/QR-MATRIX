
import streamlit as st
import matplotlib.pyplot as plt
from PIL import Image

from modules.qr_generator import generate_qr, generate_student_data
from modules.matrix_analyzer import (
    convert_to_binary_matrix,
    analyze_matrix,
    verify_matrix
)
from modules.qr_scanner import scan_qr
from modules.qr_comparator import compare_matrices


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="QR MATRIX",
    page_icon="🔳",
    layout="wide"
)


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #101710;
    color: white;
}

h1, h2, h3 {
    color: #B6F36B;
}

.stButton > button {
    background-color: #B6F36B;
    color: #101710;
    border-radius: 8px;
    border: none;
    font-weight: bold;
    width: 100%;
    padding: 10px;
}

.stButton > button:hover {
    background-color: #d0ff91;
    color: black;
}

[data-testid="stMetric"] {
    background-color: #1B281C;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🔳 QR MATRIX")

st.sidebar.caption(
    "QR Code Generator & Pattern Analyzer"
)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Generate QR",
        "Matrix Analyzer",
        "QR Scanner",
        "QR Comparator"
    ]
)


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.title("QR MATRIX")

    st.subheader(
        "QR Code Generator & Pattern Analyzer"
    )

    st.write(
        "Explore how information is represented "
        "through two-dimensional binary patterns."
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric("Technology", "Python")
    col2.metric("Mathematics", "Matrices")
    col3.metric("Representation", "Binary")

    st.markdown("---")

    st.subheader("What Can You Do?")

    st.write("""
    - Generate QR codes from text and website URLs.
    - Create QR codes containing student details.
    - Convert QR patterns into binary matrices.
    - Calculate black and white modules.
    - Analyse matrix dimensions and percentages.
    - Visualize QR patterns using graphs.
    """)

    st.info(
        "Start by selecting Generate QR from the sidebar."
    )


# ==========================================
# QR GENERATOR PAGE
# ==========================================

elif page == "Generate QR":

    st.title("Generate Your QR Code")

    st.write(
        "Enter your information below to create a QR code."
    )

    st.markdown("---")

    input_type = st.radio(
        "What would you like to encode?",
        [
            "Text",
            "Website URL",
            "Student Details"
        ],
        horizontal=True
    )

    user_input = ""

    # TEXT INPUT

    if input_type == "Text":

        user_input = st.text_area(
            "Enter your text",
            placeholder="Type any message or information here...",
            height=120
        )

    # WEBSITE INPUT

    elif input_type == "Website URL":

        user_input = st.text_input(
            "Enter website URL",
            placeholder="https://example.com"
        )

    # STUDENT DETAILS INPUT

    elif input_type == "Student Details":

        st.subheader("Student Information")

        name = st.text_input("Student Name")
        roll = st.text_input("Roll Number")
        course = st.text_input("Course")
        college = st.text_input("College")

        if all([
            name.strip(),
            roll.strip(),
            course.strip(),
            college.strip()
        ]):

            user_input = generate_student_data(
                name,
                roll,
                course,
                college
            )

    st.markdown("---")

    # GENERATE BUTTON

    if st.button("GENERATE QR CODE"):

        if not user_input.strip():

            st.warning(
                "Please enter all required information."
            )

        elif (
            input_type == "Website URL"
            and not user_input.strip().lower().startswith(
                ("http://", "https://")
            )
        ):

            st.error(
                "Please enter a valid URL starting with "
                "http:// or https://"
            )

        else:

            try:

                image, path = generate_qr(
                    user_input,
                    "user_qr.png"
                )

                st.session_state.qr_image = image
                st.session_state.qr_data = user_input
                st.session_state.qr_path = str(path)

                st.success(
                    "QR Code generated successfully!"
                )

            except Exception as error:

                st.error(
                    f"Generation failed: {error}"
                )

    # DISPLAY GENERATED QR

    if "qr_image" in st.session_state:

        st.markdown("---")

        st.subheader("Your Generated QR Code")

        col1, col2 = st.columns(2)

        with col1:

            st.image(
                st.session_state.qr_image,
                caption="Generated QR Code",
                width=280
            )

        with col2:

            st.write("**Encoded Information:**")

            st.code(st.session_state.qr_data)

            with open(
                st.session_state.qr_path,
                "rb"
            ) as file:

                qr_bytes = file.read()

            st.download_button(
                label="Download QR Code",
                data=qr_bytes,
                file_name="my_qr_code.png",
                mime="image/png"
            )


# ==========================================
# MATRIX ANALYZER PAGE
# ==========================================

elif page == "Matrix Analyzer":

    st.title("QR Pattern Analyzer")

    st.write(
        "Explore the mathematical structure "
        "of your generated QR code."
    )

    st.markdown("---")

    if "qr_image" not in st.session_state:

        st.warning(
            "Please generate a QR code first "
            "using the Generate QR section."
        )

    else:

        # CONVERT QR INTO BINARY MATRIX

        matrix = convert_to_binary_matrix(
            st.session_state.qr_image
        )

        # ANALYSE MATRIX

        results = analyze_matrix(matrix)

        # MATRIX STATISTICS

        st.subheader("Matrix Statistics")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Rows",
            results["rows"]
        )

        col2.metric(
            "Columns",
            results["columns"]
        )

        col3.metric(
            "Total Modules",
            results["total_modules"]
        )

        col4, col5 = st.columns(2)

        col4.metric(
            "Black Modules",
            results["black_modules"]
        )

        col5.metric(
            "White Modules",
            results["white_modules"]
        )

        # PERCENTAGE DISTRIBUTION

        st.markdown("---")

        st.subheader("Black & White Distribution")

        col1, col2 = st.columns(2)

        col1.metric(
            "Black Percentage",
            f'{results["black_percentage"]}%'
        )

        col2.metric(
            "White Percentage",
            f'{results["white_percentage"]}%'
        )

        # QR DENSITY ANALYSIS

        st.markdown("---")

        st.subheader("QR Density Analysis")

        total_modules = results["total_modules"]

        if total_modules > 0:

            black_density = (
                results["black_modules"] /
                total_modules
            ) * 100

            white_density = (
                results["white_modules"] /
                total_modules
            ) * 100

            st.write(
                f"Black module density: {black_density:.2f}%"
            )

            st.progress(int(black_density))

            st.write(
                f"White module density: {white_density:.2f}%"
            )

            st.progress(int(white_density))

        else:

            st.warning("No modules available for density analysis.")

        # BINARY MATRIX DISPLAY

        st.markdown("---")

        st.subheader("Binary Matrix Visualization")

        show_matrix = st.checkbox(
            "Display binary matrix values"
        )

        if show_matrix:

            st.write(
                "Binary Matrix (0 = White, 1 = Black)"
            )

            st.dataframe(
                matrix,
                use_container_width=True
            )

            st.subheader("QR Matrix Heatmap")

            fig, ax = plt.subplots(figsize=(8, 8))

            ax.imshow(
                matrix,
                cmap="binary",
                interpolation="nearest"
            )

            ax.set_title("QR Code Binary Pattern")
            ax.set_xlabel("Columns")
            ax.set_ylabel("Rows")

            st.pyplot(fig)

            plt.close(fig)

        # GRAPH

        st.markdown("---")

        st.subheader("Pattern Distribution Graph")

        fig, ax = plt.subplots(figsize=(8, 4))

        ax.bar(
            ["Black Modules", "White Modules"],
            [
                results["black_modules"],
                results["white_modules"]
            ]
        )

        ax.set_ylabel("Number of Modules")

        ax.set_title(
            "QR Code Black & White Distribution"
        )

        st.pyplot(fig)

        plt.close(fig)

        # ACCURACY VERIFICATION

        st.markdown("---")

        st.subheader("Accuracy Verification")

        checks = verify_matrix(matrix)

        for check, passed in checks.items():

            if passed:

                st.success(f"✓ {check}")

            else:

                st.error(f"✗ {check}")

        st.success(
            "QR Pattern Analysis Completed!"
        )


# ==========================================
# QR SCANNER PAGE
# ==========================================

elif page == "QR Scanner":

    st.title("QR Code Scanner")

    st.write(
        "Upload an existing QR code image "
        "to retrieve its encoded information."
    )

    st.markdown("---")

    uploaded_file = st.file_uploader(
        "Upload QR Code Image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)

        col1, col2 = st.columns(2)

        with col1:

            st.image(
                image,
                caption="Uploaded QR Code",
                width=280
            )

        with col2:

            st.subheader("Scanning Result")

            if st.button("SCAN QR CODE"):

                result = scan_qr(image)

                if result["success"]:

                    st.success(result["message"])

                    st.write("Decoded Information:")

                    st.code(result["data"])

                else:

                    st.warning(result["message"])


# ==========================================
# QR COMPARATOR PAGE
# ==========================================

elif page == "QR Comparator":

    st.title("QR Pattern Comparator")

    st.write(
        "Compare two QR codes and explore "
        "their mathematical differences."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("QR Code 1")

        file1 = st.file_uploader(
            "Upload First QR Code",
            type=["png", "jpg", "jpeg"],
            key="qr_file_1"
        )

    with col2:

        st.subheader("QR Code 2")

        file2 = st.file_uploader(
            "Upload Second QR Code",
            type=["png", "jpg", "jpeg"],
            key="qr_file_2"
        )

    if file1 is not None and file2 is not None:

        image1 = Image.open(file1).convert("RGB")
        image2 = Image.open(file2).convert("RGB")

        col1, col2 = st.columns(2)

        with col1:
            st.image(image1, caption="First QR Code")

        with col2:
            st.image(image2, caption="Second QR Code")

        if st.button("COMPARE QR CODES"):

            matrix1 = convert_to_binary_matrix(image1)
            matrix2 = convert_to_binary_matrix(image2)

            results = compare_matrices(
                matrix1,
                matrix2
            )

            st.markdown("---")

            st.subheader("Comparison Results")

            col1, col2 = st.columns(2)

            with col1:

                st.write("**QR Code 1**")

                st.metric(
                    "Dimensions",
                    f"{results['matrix1_dimensions'][0]} × "
                    f"{results['matrix1_dimensions'][1]}"
                )

                st.metric(
                    "Black Modules",
                    results["matrix1_black"]
                )

                st.metric(
                    "White Modules",
                    results["matrix1_white"]
                )

            with col2:

                st.write("**QR Code 2**")

                st.metric(
                    "Dimensions",
                    f"{results['matrix2_dimensions'][0]} × "
                    f"{results['matrix2_dimensions'][1]}"
                )

                st.metric(
                    "Black Modules",
                    results["matrix2_black"]
                )

                st.metric(
                    "White Modules",
                    results["matrix2_white"]
                )

            st.markdown("---")

            if results["same_dimensions"]:

                st.subheader("Pattern Similarity")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Matching Positions",
                    results["matching_modules"]
                )

                col2.metric(
                    "Different Positions",
                    results["different_modules"]
                )

                st.metric(
                    "Pattern Similarity",
                    f"{results['similarity_percentage']}%"
                )

                st.info(
                    "Similarity represents matching binary "
                    "positions, not similarity of the encoded "
                    "information or QR decoding reliability."
                )

            else:

                st.warning(
                    "The QR matrices have different dimensions. "
                    "Position-by-position comparison is unavailable."
                )
