# Sales Agent – AI-Powered CRM & Email Automation

## Overview
This project is an AI-powered Sales Agent built using LangChain and Groq LLM.  
The agent understands natural language instructions and autonomously performs sales operations such as managing CRM contacts and sending follow-up emails.

The agent integrates with:
- **HubSpot CRM API** (real integration)
- **SendGrid Email API** (real integration)

This project was developed as part of the internship capstone.

---

## Features
- Natural language intent detection
- Create, retrieve, and update CRM contacts
- Draft and send professional sales emails
- Robust error handling and safe JSON parsing
- Real API integrations with external services

---

## Tech Stack
- Python
- LangChain
- Groq LLM (llama-3.1-8b-instant)
- HubSpot CRM API
- SendGrid Email API

---

## Architecture
User Input → LLM (Intent Detection) → Tool Routing → External APIs → Response

Modules:
- `agent_runner.py` – intent detection and routing
- `hubspot_api_wrapper.py` – CRM operations
- `email_api_wrapper.py` – email sending
- LangChain tools for CRM and Email actions

---

## Supported Commands (Examples)
- Create a contact for Rahul with email rahul@test.com
- Show me the contact for rahul@test.com
- Update rahul@test.com phone 8888888888
- Draft a follow-up email for rahul@test.com

Prompt 1
Create a contact for Rahul Sharma with email rahul@gmail.com and phone 8888888888

Prompt 2
Create a contact for Rahul Sharma with email rahul@gmail.com

Prompt 3
Show me the contact for rahul@gmail.com

Prompt 4
Show me the contact for unknownuser@gmail.com

Prompt 5
Update rahul@gmail.com phone to 9999999999

Prompt 6
Update phone number to 7777777777

Prompt 7
Please save Rahul’s details, his email is rahul@gmail.com

Prompt 8
I want to see Rahul’s contact details

Prompt 9
Tell me a joke
---

## How to Run
```bash
source .venv/bin/activate
python3 src/main.py
# Capstone_project_Sales_Agent
