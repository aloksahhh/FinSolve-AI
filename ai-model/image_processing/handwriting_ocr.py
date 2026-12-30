
import os
import torch

from PIL import Image
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

from image_processing.line_segmenter import segment_handwriting_lines


MODEL_NAME = "microsoft/trocr-small-handwritten"

_processor = None
_model = None
_device = None


def load_handwriting_model():
    """
    Load the pretrained TrOCR handwriting model.
    """

    global _processor, _model, _device

    if _processor is not None and _model is not None:
        return _processor, _model, _device

    print("Loading handwritten OCR model...")

    _device = (
        "mps"
        if torch.backends.mps.is_available()
        else "cpu"
    )

    _processor = TrOCRProcessor.from_pretrained(MODEL_NAME)

    _model = VisionEncoderDecoderModel.from_pretrained(
        MODEL_NAME
    )

    _model.to(_device)
    _model.eval()

    print(f"Handwriting OCR model loaded on: {_device}")

    return _processor, _model, _device


def recognize_handwriting_line(image):
    """
    Recognize text from one handwritten line.
    """

    processor, model, device = load_handwriting_model()

    pixel_values = processor(
        images=image,
        return_tensors="pt"
    ).pixel_values

    pixel_values = pixel_values.to(device)

    with torch.inference_mode():

        generated_ids = model.generate(
            pixel_values,
            max_new_tokens=128
        )

    extracted_text = processor.batch_decode(
        generated_ids,
        skip_special_tokens=True
    )[0]

    return extracted_text.strip()


def extract_handwritten_text(image_path):
    """
    Recognize a complete handwritten page.

    The page is segmented into individual lines.
    Each line is recognized separately using TrOCR.

    Returns:
        Combined recognized text.
    """

    if not image_path:
        raise ValueError("Image path cannot be empty.")

    if not os.path.isfile(image_path):
        raise FileNotFoundError(
            f"Image file not found: {image_path}"
        )

    # Detect and crop individual text lines.
    line_images = segment_handwriting_lines(image_path)

    if not line_images:
        return ""

    print(f"Detected handwritten lines: {len(line_images)}")

    recognized_lines = []

    # Recognize each line separately.
    for index, line_image in enumerate(line_images, start=1):

        print(f"Recognizing line {index}...")

        text = recognize_handwriting_line(line_image)

        if text:
            recognized_lines.append(text)

    return "\n".join(recognized_lines)
