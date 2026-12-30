
import cv2


def preprocess_image(image):
    """
    Prepare an image for OCR.

    Processing steps:
    1. Convert to grayscale.
    2. Resize small images.
    3. Reduce noise.
    4. Apply adaptive thresholding.

    Returns:
        processed_image: Binary image suitable for initial OCR testing.
    """

    if image is None:
        raise ValueError("Input image cannot be empty.")

    if len(image.shape) not in (2, 3):
        raise ValueError("Invalid image format.")

    # Step 1: Convert the image to grayscale.
    if len(image.shape) == 3:
        gray_image = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )
    else:
        gray_image = image.copy()

    # Step 2: Enlarge small images to improve text visibility.
    height, width = gray_image.shape

    if width < 1200:
        scale_factor = 1200 / width

        new_width = 1200
        new_height = int(height * scale_factor)

        gray_image = cv2.resize(
            gray_image,
            (new_width, new_height),
            interpolation=cv2.INTER_CUBIC
        )

    # Step 3: Reduce image noise.
    denoised_image = cv2.GaussianBlur(
        gray_image,
        (3, 3),
        0
    )

    # Step 4: Convert the image into black and white.
    processed_image = cv2.adaptiveThreshold(
        denoised_image,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    return processed_image

