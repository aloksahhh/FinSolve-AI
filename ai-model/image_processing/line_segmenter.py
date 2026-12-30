
import cv2
import numpy as np
from PIL import Image


def segment_handwriting_lines(image_path):
    """
    Detect and crop individual handwritten text lines.

    Processing:
    1. Load the image.
    2. Detect long horizontal notebook lines.
    3. Remove detected lines.
    4. Calculate horizontal pixel projection.
    5. Separate handwriting into individual lines.
    6. Crop and return each line as a PIL image.
    """

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to load handwriting image.")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    height, width = gray.shape

    # Step 1: Convert the image into binary format.
    _, binary = cv2.threshold(
        gray,
        170,
        255,
        cv2.THRESH_BINARY_INV
    )

    # Step 2: Detect long horizontal notebook lines.
    detected_lines = cv2.HoughLinesP(
        binary,
        rho=1,
        theta=np.pi / 180,
        threshold=150,
        minLineLength=int(width * 0.35),
        maxLineGap=int(width * 0.03)
    )

    line_mask = np.zeros_like(gray)

    if detected_lines is not None:

        detected_lines = np.asarray(
            detected_lines
        ).reshape(-1, 4)

        for line in detected_lines:

            x1, y1, x2, y2 = map(int, line)

            angle = abs(
                np.degrees(
                    np.arctan2(y2 - y1, x2 - x1)
                )
            )

            if angle <= 2:

                cv2.line(
                    line_mask,
                    (x1, y1),
                    (x2, y2),
                    255,
                    3
                )

    # Step 3: Remove detected notebook lines.
    cleaned_gray = cv2.inpaint(
        gray,
        line_mask,
        5,
        cv2.INPAINT_TELEA
    )

    # Step 4: Generate a cleaned binary image.
    _, cleaned_binary = cv2.threshold(
        cleaned_gray,
        170,
        255,
        cv2.THRESH_BINARY_INV
    )

    # Step 5: Calculate horizontal pixel projection.
    row_projection = np.sum(
        cleaned_binary > 0,
        axis=1
    )

    # Increased from 5 to 20 to ignore weak noise.
    active_rows = row_projection > 20

    # Step 6: Group active rows into handwriting lines.
    groups = []

    start = None
    previous = None

    for y, active in enumerate(active_rows):

        if active:

            if start is None:
                start = y

            previous = y

        elif start is not None:

            if y - previous > 18:

                if previous - start >= 8:
                    groups.append((start, previous))

                start = None
                previous = None

    if start is not None and previous - start >= 8:
        groups.append((start, previous))

    # Step 7: Crop individual handwriting regions.
    line_images = []

    for y1, y2 in groups:

        y1 = max(0, y1 - 15)
        y2 = min(height, y2 + 16)

        line_region = cleaned_binary[y1:y2, :]

        columns = np.sum(
            line_region > 0,
            axis=0
        )

        active_columns = np.where(columns > 0)[0]

        if len(active_columns) == 0:
            continue

        x1 = max(0, active_columns[0] - 20)
        x2 = min(width, active_columns[-1] + 21)

        cropped_line = cleaned_gray[y1:y2, x1:x2]

        pil_image = Image.fromarray(
            cropped_line
        ).convert("RGB")

        line_images.append(pil_image)

    return line_images
