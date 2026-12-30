
import pytesseract


def extract_printed_text(image):
    """
    Extract printed text from a preprocessed image.

    Args:
        image: Preprocessed image in OpenCV format.

    Returns:
        Extracted text as a string.
    """

    if image is None:
        raise ValueError("Input image cannot be empty.")

    # OCR configuration:
    # OEM 3: Use the default OCR engine.
    # PSM 6: Assume a uniform block of text.
    config = "--oem 3 --psm 6"

    extracted_text = pytesseract.image_to_string(
        image,
        lang="eng",
        config=config
    )

    return extracted_text.strip()

