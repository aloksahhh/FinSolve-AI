
import os
import cv2


def load_image(image_path):
    """
    Load an image from the given file path.

    Returns:
        image: OpenCV image in BGR format.
    """

    if not image_path:
        raise ValueError("Image path cannot be empty.")

    if not os.path.isfile(image_path):
        raise FileNotFoundError(
            f"Image file not found: {image_path}"
        )

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError(
            "Unable to read the image. Please check the file format."
        )

    return image
