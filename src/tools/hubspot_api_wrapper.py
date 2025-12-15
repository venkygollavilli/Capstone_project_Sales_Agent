# src/tools/hubspot_api_wrapper.py

import os
import requests
from typing import Dict, Any

class HubSpotCRM:
    def __init__(self):
        self.api_key = os.getenv("HUBSPOT_API_KEY")

        if not self.api_key:
            raise ValueError("HUBSPOT_API_KEY not found in environment variables")

        # ✅ THIS WAS MISSING
        self.base_url = "https://api.hubapi.com"

        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    # -------------------------------------------------
    # GET CONTACT BY EMAIL
    # -------------------------------------------------
    def get_contact_by_email(self, email: str):
        url = f"{self.base_url}/crm/v3/objects/contacts/search"

        payload = {
            "filterGroups": [{
                "filters": [{
                    "propertyName": "email",
                    "operator": "EQ",
                    "value": email
                }]
            }]
        }

        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()

        results = response.json().get("results", [])
        return results[0] if results else None

    # -------------------------------------------------
    # CREATE CONTACT
    # -------------------------------------------------
    def create_contact(self, data: Dict[str, Any]):
        properties = {
            "email": data.get("email"),
            "firstname": data.get("firstname"),
            "lastname": data.get("lastname"),
            "phone": data.get("phone"),
            "company": data.get("company"),
            "jobtitle": data.get("jobtitle")
        }

        # Remove empty values
        properties = {k: v for k, v in properties.items() if v}

        payload = {
            "properties": properties
        }

        response = requests.post(
            f"{self.base_url}/crm/v3/objects/contacts",
            headers=self.headers,
            json=payload
        )

        response.raise_for_status()
        return response.json()

    # -------------------------------------------------
    # UPDATE CONTACT
    # -------------------------------------------------
    def update_contact(self, contact_id: str, updates: Dict[str, Any]):
        payload = {
            "properties": {k: v for k, v in updates.items() if v}
        }

        response = requests.patch(
            f"{self.base_url}/crm/v3/objects/contacts/{contact_id}",
            headers=self.headers,
            json=payload
        )

        response.raise_for_status()
        return response.json()
