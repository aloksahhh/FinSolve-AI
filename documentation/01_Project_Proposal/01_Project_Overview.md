# FinSolve AI
## Multi-Model Financial Word Problem Solver

**Project Type:** Final Year Academic Project  
**Project Domain:** Artificial Intelligence, Machine Learning and Financial Technology  
**Document:** Project Overview  
**Version:** 0.1 — Initial Draft  
**Status:** Proposed

---

## 1. Project Introduction

FinSolve AI is an AI-powered financial word problem-solving system designed to understand and solve financial questions written in natural language.

The system will use multiple artificial intelligence models to independently interpret and solve financial problems. It will combine AI-generated solutions with deterministic financial calculation engines to verify numerical results and improve reliability.

The application will provide users with final answers, step-by-step calculations, explanations and comparisons between model outputs through a responsive web interface.

## 2. Problem Statement

Traditional financial calculators generally require users to understand financial formulas and manually enter structured values. This can make solving word-based financial problems difficult for users without financial or mathematical knowledge.

General-purpose AI systems can interpret natural-language questions, but their mathematical calculations and financial assumptions may sometimes be incorrect or inconsistent.

Therefore, a system is needed that can understand financial questions in natural language, generate solutions using multiple AI models and independently verify calculations using reliable financial formulas.

## 3. Proposed Solution

FinSolve AI will provide an integrated platform that:

1. Accepts financial questions written in natural language.
2. Identifies the financial problem category and extracts relevant parameters.
3. Uses three AI models to independently generate solutions.
4. Includes a custom-developed and fine-tuned financial AI model.
5. Uses deterministic financial calculation engines to verify numerical results.
6. Compares AI-generated solutions and identifies discrepancies.
7. Presents the verified or appropriately qualified answer with step-by-step explanations.
8. Maintains user calculation history.

## 4. Project Objectives

- Develop a responsive web-based financial problem-solving application.
- Learn and develop a small AI model from scratch.
- Fine-tune a pretrained language model for financial word problems.
- Integrate three AI models into one solving system.
- Develop reliable financial calculation and verification engines.
- Generate understandable step-by-step solutions.
- Evaluate the accuracy and reliability of the developed system.
- Deploy the application on cloud infrastructure for public access.

## 5. Project Scope

The initial system will focus on financial mathematics problems, including:

- Simple interest and compound interest.
- Loan EMI and repayment calculations.
- Present value and future value.
- Profit, loss and discount.
- Annuities and recurring savings.
- Return on investment and CAGR.
- Depreciation.

Additional financial problem categories may be included as development progresses.

The application will initially focus on numerical financial problem-solving. It will not be presented as a replacement for professional financial advice.

## 6. Proposed Technology Stack

| Component | Proposed Technology |
|---|---|
| Frontend | React, TypeScript |
| Backend | Java 21, Spring Boot |
| AI Development | Python, PyTorch |
| Model Fine-tuning | Hugging Face, PEFT, LoRA |
| AI Model API | FastAPI |
| External AI Models | OpenAI GPT, Google Gemini |
| Database | MySQL |
| Security | Spring Security, JWT |
| Containerization | Docker |
| Version Control | Git, GitHub |
| Deployment | Cloud Infrastructure |

*Final versions, providers and model selections will be documented when they are evaluated and confirmed.*

## 7. Expected Outcome

The expected outcome is a publicly accessible, responsive web application capable of understanding financial word problems, generating solutions through multiple AI models, checking calculations through independent financial engines and presenting understandable explanations.

The project will also include an evaluation of the custom fine-tuned model and the overall multi-model verification approach.

## 8. Proposed Research Contribution

The project will investigate whether combining a specialized fine-tuned financial language model, external AI models and deterministic calculation verification can improve the reliability and explainability of natural-language financial problem-solving.

The actual performance and limitations will be established through experiments and documented results.

---

**Document Status:** Initial Proposal Draft  
**Project Name:** FinSolve AI