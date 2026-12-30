
<div align="center">

# Autonomous WhatsApp CRM Lead Qualification Bot

### AI-Powered Conversational Lead Qualification & CRM Automation

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=18&duration=3000&pause=1000&color=20C997&center=true&vCenter=true&width=650&lines=Intelligent+Lead+Qualification;Conversational+CRM+Automation;Ollama+%2B+Qwen+AI;Human-in-the-Loop+Escalation" alt="Typing SVG" />

<br/>

An AI-assisted lead qualification and customer conversation management system developed as part of the **Datheon Internship Program**.

<br/>

<img src="https://img.shields.io/badge/Internship-Datheon-20C997?style=for-the-badge" alt="Datheon Internship"/>
<img src="https://img.shields.io/badge/AI-Ollama%20%2B%20Qwen-blue?style=for-the-badge" alt="Ollama and Qwen"/>
<img src="https://img.shields.io/badge/Frontend-HTML%20%7C%20CSS-orange?style=for-the-badge" alt="HTML and CSS"/>
<img src="https://img.shields.io/badge/Status-Prototype-orange?style=for-the-badge" alt="Prototype"/>

<br/><br/>

<a href="#overview">Overview</a> •
<a href="#features">Features</a> •
<a href="#technology-stack">Tech Stack</a> •
<a href="#architecture">Architecture</a> •
<a href="#installation">Installation</a> •
<a href="#screenshots">Screenshots</a>

</div>

---

## Table of Contents

- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [System Architecture](#architecture)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Testing](#testing)
- [Security Considerations](#security)
- [Limitations and Future Improvements](#future-improvements)
- [Internship](#internship)
- [Author](#author)

---

## Overview

Small businesses frequently receive customer enquiries through messaging platforms. Manually reviewing each enquiry, collecting missing information, determining customer intent, and forwarding leads to the appropriate person can become time-consuming.

The **Autonomous WhatsApp CRM Lead Qualification Bot** explores how conversational AI and automation can streamline this process.

The system is designed to capture incoming enquiries, maintain conversation context, extract relevant customer information, evaluate lead qualification details, and identify conversations that require human intervention.

It combines a Python backend, a lightweight web interface, and a locally running AI model through Ollama to demonstrate an AI-assisted conversational CRM workflow.

> **Project scope:** This repository contains a prototype with a local message simulation workflow. It does not represent a production WhatsApp integration unless Meta WhatsApp Cloud API connectivity has been separately configured and tested.

---

## Problem Statement

Traditional lead management workflows often involve:

- Manually reviewing customer enquiries.
- Repeatedly asking customers for missing information.
- Tracking conversations across multiple interactions.
- Identifying potentially valuable leads.
- Forwarding complicated enquiries to human representatives.

These processes can introduce delays and make customer enquiry management less efficient.

This project explores an automated conversational workflow that assists with lead intake, qualification, conversation management, and escalation.

---

## Features

### 1. Lead Intake

Accepts customer enquiries and captures relevant information, including:

- Service requested.
- Customer location.
- Problem or requirement.
- Preferred appointment date.
- Preferred appointment time.
- Contact and conversation details.

### 2. AI-Powered Conversational Qualification

Uses the Qwen language model through Ollama to process customer messages and support conversational lead qualification.

The workflow is designed to identify customer requirements and collect missing information through successive interactions.

### 3. Conversation Management

Maintains conversation context so information provided in earlier messages can be used during subsequent interactions.

### 4. Lead Scoring

Supports evaluation of incoming leads based on available qualification information.

### 5. Human Escalation

Identifies conversations that require additional attention and supports routing them for human follow-up.

### 6. WhatsApp-Style Message Simulation

Provides a local testing workflow for demonstrating incoming messages and automated responses without requiring a paid WhatsApp number.

### 7. Web-Based Interface

Provides a browser-based interface built using HTML and CSS for interacting with the application.

---

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| AI Runtime | Ollama |
| Language Model | Qwen |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Testing | pytest |

### Technology Badges

<div align="center">

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
<img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white"/>
<img src="https://img.shields.io/badge/Qwen-AI-blue?style=for-the-badge"/>
<img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white"/>
<img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white"/>
<img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black"/>
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white"/>
<img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white"/>

</div>

---

## System Architecture

The following diagram illustrates the intended application workflow.

```mermaid
flowchart TD
    A["Customer Enquiry"] --> B["Message Intake"]
    B --> C["FastAPI Backend"]
    C --> D["Conversation Context"]
    D --> E["Ollama + Qwen"]
    E --> F["Lead Information Extraction"]
    F --> G["Lead Scoring"]
    G --> H{"Human Intervention Needed?"}
    H -->|"No"| I["Automated Response"]
    H -->|"Yes"| J["Human Escalation"]
    I --> K["PostgreSQL Database"]
    J --> K
    K --> L["Conversation History"]
    M["HTML / CSS / JavaScript Interface"] <--> C
```

### Workflow Explanation

1. A customer sends an enquiry through the web interface or local simulator.
2. The FastAPI backend receives and processes the message.
3. Existing conversation context is retrieved.
4. Ollama runs the Qwen model to support message processing and conversational responses.
5. Relevant customer information is extracted.
6. Available lead information is evaluated.
7. An automated response is generated.
8. Conversation information is stored for continuity and follow-up.
9. Conversations requiring additional attention are escalated.

---

## Project Structure

The application is organised into backend components, frontend resources, tests, and documentation.

```text
Datheon_Autonomous_WhatsApp_CRM_Lead_Qualification_Bot/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── models/
│   │   ├── schemas/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── alembic/
│
├── screenshots/
│   ├── chat.png
│   ├── escalation.png
│   └── demo.gif
│
├── README.md
├── .gitignore
└── .env.example
```

---

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- PostgreSQL.
- Git.
- Ollama.
- Qwen model downloaded through Ollama.

### 1. Clone the Repository

```bash
git clone https://github.com/Sumaya04122006/Datheon_Autonomous_WhatsApp_CRM_Lead_Qualification_Bot.git

cd Datheon_Autonomous_WhatsApp_CRM_Lead_Qualification_Bot
```

### 2. Install Ollama

Download Ollama from:

https://ollama.com/download

### 3. Download the Qwen Model

```bash
ollama pull qwen2.5:7b
```

### 4. Create a Python Virtual Environment

```bash
cd backend

py -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file using `.env.example` as a reference.

Configure the database connection, AI model, and other application settings.

Keep credentials and sensitive configuration out of version control.

### 7. Run Database Migrations

```bash
python -m alembic upgrade head
```

### 8. Start the Backend

```bash
python -m uvicorn app.main:app --reload
```

Open the application at:

http://127.0.0.1:8000

Follow the application's configured authentication and testing instructions.

---

## Usage

The following illustrates an example customer interaction.

**Customer:** I need AC repair.

**Bot:** Could you tell me your location?

**Customer:** Andheri, Mumbai.

**Bot:** What issue are you experiencing with your AC?

**Customer:** My AC is not cooling.

**Bot:** When would you prefer the service?

The application can use the collected information to support the lead qualification workflow.

Actual responses depend on the implemented conversation logic and model configuration.

---

## Screenshots

Screenshots from the running application can be viewed below.

### Conversation Interface

![Conversation Interface](screenshots/chat.png)

### Human Escalation Workflow

![Human Escalation](screenshots/escalation.png)

### Application Demonstration

![Application Demo](screenshots/demo.gif)

---

## Testing

Run the automated tests from the backend directory:

```bash
python -m pytest -v
```

Testing should cover the implemented functionality, including:

- API endpoint behaviour.
- Message processing.
- Conversation state management.
- Lead qualification.
- Escalation workflows.
- Database operations.

---

## Security Considerations

- Store sensitive configuration in environment variables.
- Never expose API keys or database credentials in the repository.
- Validate incoming requests.
- Validate webhook signatures when genuine webhook integration is implemented.
- Apply authentication and authorization to administrative functionality.
- Avoid storing unnecessary customer information.

---

## Limitations and Future Improvements

Potential areas for further development include:

- Production integration with Meta WhatsApp Cloud API.
- More robust lead qualification and scoring.
- Integration with business scheduling systems.
- Improved conversation analytics and reporting.
- Additional CRM integrations.
- Production deployment and monitoring.

---

## Internship

Developed as part of the **Datheon Internship Program – Autonomous WhatsApp CRM Lead Qualification Bot**, December 2026.

The project provided practical experience in:

- Backend development.
- Conversational AI integration.
- Local language model deployment using Ollama.
- Qwen model integration.
- API development.
- Database-backed application development.
- Frontend development.
- AI-assisted business workflow automation.

---

## Author

<div align="center">

### Sumaya Fathima

Bachelor of Information Technology Student

[GitHub](https://github.com/Sumaya04122006) • [LinkedIn](https://linkedin.com/in/sumaya-fathima-7148063a9)

</div>

---

<div align="center">

**Developed as part of the Datheon Internship Program**

*Exploring conversational AI and automation for practical business workflows.*

</div>
