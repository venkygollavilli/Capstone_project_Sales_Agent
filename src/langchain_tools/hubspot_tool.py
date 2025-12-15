# src/langchain_tools/hubspot_tool.py

from typing import Dict, Any
from langchain.tools import tool

from src.tools.hubspot_api_wrapper import HubSpotCRM

crm = HubSpotCRM()


# ---------------------------------------------------------
# TOOL 1: GET CONTACT
# ---------------------------------------------------------
@tool
def get_contact(email: str) -> str:
    """
    Get a contact from HubSpot CRM using email.
    """
    contact = crm.get_contact_by_email(email)

    if not contact:
        return "Contact not found."

    props = contact["properties"]

    return (
        f"Name: {props.get('firstname', 'N/A')} {props.get('lastname', '')}\n"
        f"Email: {props.get('email', 'N/A')}\n"
        f"Phone: {props.get('phone', 'N/A')}\n"
        f"Company: {props.get('company', 'N/A')}\n"
        f"Job Title: {props.get('jobtitle', 'N/A')}"
    )


# ---------------------------------------------------------
# TOOL 2: CREATE CONTACT
# ---------------------------------------------------------
@tool
def create_contact(
    email: str,
    firstname: str = "",
    lastname: str = "",
    phone: str = "",
    company: str = "",
    jobtitle: str = ""
) -> str:
    """
    Create a new contact in HubSpot CRM using provided contact details.
    """
    if not email:
        return "Email is required to create a contact."

    existing = crm.get_contact_by_email(email)
    if existing:
        return "Contact already exists."

    data = {
        "email": email,
        "firstname": firstname,
        "lastname": lastname,
        "phone": phone,
        "company": company,
        "jobtitle": jobtitle
    }

    result = crm.create_contact(data)
    return f"Contact created successfully. ID: {result['id']}"


# ---------------------------------------------------------
# TOOL 3: UPDATE CONTACT
# ---------------------------------------------------------
@tool
def update_contact(email: str, firstname: str = None, lastname: str = None,
                   phone: str = None, company: str = None, jobtitle: str = None) -> str:
    """
    Update an existing contact using email.
    """
    contact = crm.get_contact_by_email(email)
    if not contact:
        return "Contact not found, cannot update."

    updates = {}
    if firstname:
        updates["firstname"] = firstname
    if lastname:
        updates["lastname"] = lastname
    if phone:
        updates["phone"] = phone
    if company:
        updates["company"] = company
    if jobtitle:
        updates["jobtitle"] = jobtitle

    crm.update_contact(contact["id"], updates)
    return "Contact updated successfully."
