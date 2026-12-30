# FinSolve AI
### Multi Modal Financial Word Problem Solving

FinSolve AI is a Python-based financial word problem solver designed to identify and solve common financial questions using Machine Learning, rule-based numerical extraction, financial calculation modules, and Optical Character Recognition (OCR).

The project aims to support multiple input formats, including typed text, printed images, handwritten images, and PDF documents, through a unified financial problem-solving system.

---

## Project Objectives

- Identify financial problem categories using custom Machine Learning models.
- Extract numerical values and financial parameters from questions.
- Solve financial problems using dedicated calculation modules.
- Recognize printed financial questions using OCR.
- Explore handwritten question recognition using Transformer-based OCR.
- Develop a modular foundation for a multimodal financial problem-solving application.

## Key Features

### 1. Machine Learning Classification

Two custom neural network models have been implemented and evaluated:

- **MLP Classifier:** Uses word embeddings, masked mean pooling, and fully connected layers.
- **LSTM Classifier:** Uses word embeddings and Long Short-Term Memory networks to learn sequential information from financial questions.

Both models classify questions into four financial categories:

1. Simple Interest
2. Compound Interest
3. Loan EMI
4. Percentage

### 2. Numerical Extraction

The numerical extraction module identifies financial values such as:

- Principal amount
- Interest rate
- Time duration
- Percentage values
- Other numerical inputs

It also handles common formats such as comma-separated numbers, months, years, and days where supported.

### 3. Financial Calculation Modules

Dedicated Python modules perform calculations for:

- Simple Interest
- Compound Interest
- Loan EMI
- Percentage and Discount

### 4. Printed Text OCR

Tesseract OCR is used to extract text from printed financial question images.

The extracted text can then be passed to the existing financial solver.

### 5. Handwriting OCR Research

The project includes an experimental handwriting recognition pipeline using Microsoft's pretrained TrOCR model.

Image preprocessing and line segmentation are used to prepare handwritten questions for recognition.

Handwriting recognition accuracy and complete end-to-end integration are still being evaluated.

---

## System Architecture

FinSolve AI follows a modular architecture that combines machine learning, rule-based processing, OCR and financial calculation modules.

```mermaid
flowchart TD
    A["FinSolve AI"] --> B["Input Layer"]

    B --> C["Text Input"]
    B --> D["Image Input"]
    B --> E["PDF Input - Planned"]

    C --> F["Question Processing"]
    D --> G["Image Preprocessing"]
    G --> H["OCR Recognition"]

    H --> F
    E -. "Future integration" .-> G

    F --> I["Problem Identification"]

    I --> J["Rule-Based Classification"]
    I --> K["MLP Classifier Fallback"]

    J --> L["Numerical Extraction"]
    K --> L

    L --> M["Financial Solver"]

    M --> N["Simple Interest"]
    M --> O["Compound Interest"]
    M --> P["Loan EMI"]
    M --> Q["Percentage and Discount"]

    N --> R["Calculated Result"]
    O --> R
    P --> R
    Q --> R
```

### Architecture Explanation

1. **Input Layer:** Accepts financial questions as text or images. PDF support is planned.
2. **Image Processing:** Preprocesses images and extracts text through OCR.
3. **Problem Identification:** Identifies the financial problem category using rule-based classification, with MLP fallback.
4. **Numerical Extraction:** Extracts principal, rate, time and other required values.
5. **Financial Solver:** Routes the question to the appropriate calculation module.
6. **Result Generation:** Produces the calculated financial answer.

The current system follows a modular architecture:

```text
                  FinSolve AI
                       |
             Input Question / Image
                       |
          +------------+------------+
          |                         |
       Text Input               Image Input
          |                         |
          |                    Image Processing
          |                         |
          |                    OCR Recognition
          |                         |
          +------------+------------+
                       |
              Extracted Question Text
                       |
             Problem Identification
                       |
          +------------+------------+
          |                         |
      Rule-Based               MLP Classifier
    Identification             (Fallback)
          |                         |
          +------------+------------+
                       |
             Numerical Extraction
                       |
             Financial Solver
                       |
          +------------+------------+
          |            |            |
       Simple       Compound      Loan EMI
      Interest      Interest
          |
       Percentage
          |
             Calculated Result
```

*Note: This diagram represents the intended system workflow. The currently demonstrated text and printed OCR paths are more complete than the full handwritten-image and PDF workflows.*

---

## Machine Learning Models

### MLP Classifier

The MLP model consists of:

- Embedding layer: 16 dimensions
- Masked mean pooling
- Fully connected layer: 16 to 32 neurons
- ReLU activation
- Output layer: 4 classes
- Adam optimizer
- Cross-entropy loss

### LSTM Classifier

The LSTM model consists of:

- Embedding layer: 16 dimensions
- LSTM hidden size: 32
- Fully connected layers
- ReLU activation
- Output layer: 4 classes
- Adam optimizer
- Cross-entropy loss
- Early stopping during training

### Dataset and Evaluation

The current dataset contains 360 financial questions distributed across four categories.

| Category | Questions |
|---|---:|
| Simple Interest | 110 |
| Compound Interest | 110 |
| Loan EMI | 100 |
| Percentage | 40 |
| **Total** | **360** |

Dataset split:

- Training: 70% (252 questions)
- Validation: 15% (54 questions)
- Testing: 15% (54 questions)

The split is stratified to maintain category proportions.

### Model Performance

| Model | Test Accuracy |
|---|---:|
| MLP Classifier | 96.30% |
| LSTM Classifier | 90.74% |

These results are from the current 54-question held-out test set. They should be interpreted in the context of the dataset's size and category distribution.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyTorch | Neural network development and training |
| Scikit-learn | Dataset splitting and evaluation |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Tesseract OCR | Printed text recognition |
| TrOCR | Experimental handwriting recognition |
| Pillow | Image loading and processing |
| OpenCV | Image preprocessing |
| Git and GitHub | Version control |

---

## Project Structure

```text
FinSolve-AI/
│
├── ai-model/
│   ├── calculation/
│   │   ├── simple_interest.py
│   │   ├── compound_interest.py
│   │   ├── loan_emi.py
│   │   └── percentage.py
│   │
│   ├── dataset/
│   │   ├── financial_problem_types.csv
│   │   ├── preprocess_dataset.py
│   │   ├── prepare_dataset.py
│   │   └── tokenizer.py
│   │
│   ├── extraction/
│   │   └── numerical_extractor.py
│   │
│   ├── image_processing/
│   │   ├── image_loader.py
│   │   ├── image_preprocessor.py
│   │   ├── printed_ocr.py
│   │   ├── handwriting_ocr.py
│   │   └── line_segmenter.py
│   │
│   ├── model/
│   │   ├── classifier.py
│   │   ├── lstm_classifier.py
│   │   ├── train.py
│   │   ├── train_lstm.py
│   │   ├── predict.py
│   │   ├── evaluate.py
│   │   ├── evaluate_lstm.py
│   │   ├── financial_classifier.pth
│   │   └── financial_lstm_classifier.pth
│   │
│   ├── solver/
│   │   └── financial_solver.py
│   │
│   └── sample_images/
│
├── documentation/
│   ├── 01_Project_Proposal/
│   ├── 02_SRS/
│   ├── 03_Dataset_Documentation/
│   ├── 04_AI_Model_Documentation/
│   └── 05_Text_Solver_Documentation/
│
├── .gitignore
└── README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.11 or compatible version
- Git
- Tesseract OCR
- VS Code or another Python IDE

### 1. Clone the Repository

```bash
git clone https://github.com/aloksahhh/FinSolve-AI.git
cd FinSolve-AI
```

### 2. Navigate to the Python Project

```bash
cd ai-model
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install Python Dependencies

Install the required libraries used by the project:

```bash
pip install torch transformers scikit-learn pandas numpy pillow pytesseract opencv-python
```

### 5. Install Tesseract OCR

On macOS using Homebrew:

```bash
brew install tesseract
```

Verify installation:

```bash
tesseract --version
```

---

## Running the Project

Run commands from inside the `ai-model` directory with the virtual environment activated.

### Run the Financial Solver

```bash
python -m solver.financial_solver
```

### Run MLP Evaluation

```bash
python -m model.evaluate
```

### Run LSTM Evaluation

```bash
python -m model.evaluate_lstm
```

### Run Printed OCR

```bash
tesseract sample_images/printed_question_01.png stdout
```

### Explore the Handwriting OCR Module

```bash
python -m image_processing.handwriting_ocr
```

*Some modules may be designed as importable components rather than standalone command-line demos. Check their source files for their actual entry points before running them directly.*

---

## Example Financial Calculation

**Input:**

Calculate the simple interest on Rs. 80,000 at 7% per annum for 4 years.

**Expected calculation:**

Simple Interest formula:

SI = (P × R × T) / 100

SI = (80000 × 7 × 4) / 100

**Simple Interest = Rs. 22,400**

**Total Amount = Rs. 1,02,400**

---

## Current Development Status

| Component | Status |
|---|---|
| Financial dataset preparation | Implemented |
| MLP classifier | Implemented and evaluated |
| LSTM classifier | Implemented and evaluated |
| Numerical extraction | Implemented |
| Financial calculation modules | Implemented |
| Rule-based financial solver | Implemented |
| Printed OCR | Demonstrated |
| Handwriting OCR using TrOCR | Experimental |
| Handwritten line segmentation | Prototype implemented |
| Complete image-to-answer integration | Under development |
| PDF processing pipeline | Planned |
| Backend API | Planned |
| Responsive frontend | Planned |

---

## Future Scope

- Improve handwriting OCR accuracy.
- Integrate image and PDF input into a unified processing pipeline.
- Improve numerical extraction from complex financial questions.
- Expand the financial question dataset.
- Develop a backend API.
- Build a responsive web frontend.
- Add support for more financial problem categories.
- Improve model generalization using larger and more diverse datasets.

---

## Documentation

Detailed project documentation is available in the `documentation/` directory, covering:

- Project proposal
- Software Requirements Specification
- Dataset design and preprocessing
- MLP and LSTM architecture, training and evaluation
- Numerical extraction
- Financial calculation modules
- Solver architecture and testing
- Current system limitations and development status

---
## Visual Demonstrations

### Printed Financial Question

The project includes a printed financial question sample used for testing the Tesseract OCR pipeline.

![Printed financial question](ai-model/sample_images/printed_question_01.png)

### Handwritten Financial Question

A handwritten financial question is used to experiment with the TrOCR handwriting recognition model.

![Handwritten financial question](ai-model/sample_images/handwritten_question_01.png)

### Handwriting Line Segmentation

The line segmentation module detects and separates handwritten text into individual line images before OCR recognition.

![Handwriting segmentation preview](ai-model/sample_images/segmentation_preview.png)

*These images demonstrate the current OCR and image-processing experiments. They do not imply that the complete handwritten image-to-answer pipeline is finished.*

---
Project: [FinSolve-AI](https://github.com/aloksahhh/FinSolve-AI)
