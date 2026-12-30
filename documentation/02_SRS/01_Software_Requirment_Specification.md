# Software Requirements Specification (SRS)
## FinSolve AI — Multi-Model Financial Word Problem Solver

**Document Version:** 0.1  
**Status:** Initial Draft  
**Project Type:** Final Year Academic Project

---

# 1. Introduction

## 1.1 Purpose

This document defines the functional and non-functional requirements of FinSolve AI. It describes the expected system behavior, user interactions, software interfaces, constraints and quality requirements.

## 1.2 Project Scope

FinSolve AI is a responsive web application that accepts financial word problems in natural language, processes them using multiple AI models and verifies numerical results using deterministic financial calculation engines.

The application aims to provide understandable, reliable and explainable financial problem-solving.

## 1.3 Intended Users

- General users who want to solve financial mathematics problems.
- Students learning financial mathematics.
- Administrators responsible for monitoring and managing the application.

# 2. Overall System Description

## 2.1 Product Perspective

FinSolve AI will operate as a browser-based application accessible through desktop, tablet and mobile devices.

The system will contain a frontend, Java backend, Python-based AI model service, financial calculation engines and a database.

## 2.2 User Classes

**General User:** Can register, log in, submit financial problems, view solutions and access calculation history.

**Administrator:** Can monitor application usage, manage supported configurations and review system activity.

## 2.3 Operating Environment

- Operating systems: macOS, Windows, Linux, Android and iOS through supported browsers.
- Frontend: Modern web browsers.
- Backend: Java 21 and Spring Boot.
- AI development and serving: Python and PyTorch.
- Database: MySQL.
- Deployment: Docker and cloud infrastructure.

# 3. Functional Requirements

## FR-01: User Registration

The system shall allow new users to create accounts using required registration information.

## FR-02: User Authentication

The system shall authenticate registered users and provide secure access to protected features.

## FR-03: Natural-Language Problem Input

The system shall allow users to submit financial word problems using ordinary text.

## FR-04: Problem Classification

The system shall identify the category of a submitted financial problem.

## FR-05: Parameter Extraction

The system shall extract relevant financial parameters such as principal, interest rate, duration, payment frequency and currency.

## FR-06: Multi-Model Processing

The system shall send supported financial problems to three AI models for independent solution generation.

## FR-07: Custom AI Model

The system shall integrate a customized and fine-tuned financial language model developed as part of this project.

## FR-08: Financial Calculation

The system shall calculate supported financial results using deterministic financial formulas.

## FR-09: Solution Verification

The system shall compare AI-generated numerical answers against independently calculated results and identify discrepancies.

## FR-10: Step-by-Step Explanation

The system shall display the financial formula, substituted values, calculation steps, assumptions and final result where applicable.

## FR-11: Calculation History

The system shall allow authenticated users to view their previous calculations.

## FR-12: Saved Solutions

The system shall allow users to save selected solutions for future reference.

## FR-13: Dashboard

The system shall provide users with a dashboard showing relevant account and calculation information.

## FR-14: Administrator Functions

The system shall provide authorized administrators with access to appropriate management and monitoring functions.

## FR-15: Error Handling

The system shall handle invalid inputs, incomplete parameters, unavailable AI providers and calculation failures appropriately.

# 4. Non-Functional Requirements

## NFR-01: Performance

The application should respond efficiently under its intended deployment capacity. AI processing time and external provider delays shall be measured during testing.

## NFR-02: Security

The system shall protect user accounts and data using secure authentication, password hashing, authorization and appropriate API security controls.

## NFR-03: Reliability

The system shall handle individual AI provider failures without incorrectly presenting unverified results as verified.

## NFR-04: Accuracy

Supported numerical calculations shall use deterministic formulas and appropriate decimal precision. AI agreement alone shall not be treated as proof of correctness.

## NFR-05: Usability

The interface shall be understandable and usable by people without advanced financial or technical knowledge.

## NFR-06: Responsiveness

The web application shall adapt its layout to desktop, tablet and mobile screen sizes.

## NFR-07: Maintainability

The application shall use modular code organization and documented interfaces to support future development.

## NFR-08: Scalability

The cloud deployment shall support capacity expansion according to resource availability and application demand.

## NFR-09: Data Integrity

The database shall maintain appropriate relationships, constraints and consistency for stored user and calculation data.

## NFR-10: Explainability

The application shall provide understandable calculation steps and communicate uncertainty or disagreement where verification is incomplete.

# 5. External Interface Requirements

## 5.1 User Interface

The application shall provide:

- Landing page.
- Registration and login pages.
- User dashboard.
- Financial problem input page.
- Solution and comparison page.
- Calculation history.
- User settings.

## 5.2 Software Interfaces

The system shall communicate through:

- REST APIs between React and Spring Boot.
- Internal API communication between Spring Boot and the Python AI service.
- External APIs for OpenAI and Google Gemini.
- Database connectivity between Spring Boot and MySQL.

# 6. System Constraints

- The development computer has Apple Silicon and 8 GB RAM.
- Large-scale model training may require cloud GPU resources.
- External AI services depend on provider availability and API limits.
- Only supported financial problem categories can receive deterministic verification.
- Missing or ambiguous input parameters must not be silently invented.

# 7. Assumptions

- Users have internet connectivity to access the deployed application.
- External AI providers offer accessible APIs.
- Appropriate model licenses permit the intended project usage.
- Cloud infrastructure will be selected according to cost, availability and deployment requirements.

# 8. Acceptance Criteria

The project will be considered functionally complete when:

1. Users can register and authenticate.
2. Users can submit supported financial word problems.
3. The system can classify problems and extract relevant parameters.
4. Three AI models can generate independent solutions.
5. Supported numerical results can be calculated using deterministic financial engines.
6. The system can identify disagreements and report verification status.
7. Users can view understandable solution steps.
8. Calculation history works correctly.
9. The responsive web application is deployed and publicly accessible.
10. Testing and model evaluation results are documented.

---

**Document Status:** Initial Requirements Draft  
**Project:** FinSolve AI