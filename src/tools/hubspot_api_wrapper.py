# src/tools/hubspot_real_wrapper.py

import os
import requests

class HubSpotCRM:
    BASE_URL = "https://api.hubapi.com"

    def __init__(self):
        self.token = os.getenv("HUBSPOT_PRIVATE_TOKEN")
        if not self.token:
            raise ValueError("HUBSPOT_PRIVATE_TOKEN missing from .env")

        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json"
        }

    # ----------------------------------------------------
    # 1. SEARCH CONTACT BY EMAIL
    # ----------------------------------------------------
    def get_contact_by_email(self, email: str):
        url = f"{self.BASE_URL}/crm/v3/objects/contacts/search"

        payload = {
            "filterGroups": [
                {
                    "filters": [
                        {
                            "propertyName": "email",
                            "operator": "EQ",
                            "value": email
                        }
                    ]
                }
            ]
        }

        r = requests.post(url, json=payload, headers=self.headers)
        data = r.json()

        if data.get("total", 0) == 0:
            return None

        contact = data["results"][0]
        return {
            "id": contact["id"],
            "properties": contact["properties"]
        }

    # ----------------------------------------------------
    # 2. CREATE CONTACT
    # ----------------------------------------------------
    def create_contact(self, properties: dict):
        url = f"{self.BASE_URL}/crm/v3/objects/contacts"
        payload = {"properties": properties}

        r = requests.post(url, json=payload, headers=self.headers)
        data = r.json()

        if "id" not in data:
            raise ValueError(f"Error creating contact: {data}")

        return data

    # ----------------------------------------------------
    # 3. UPDATE CONTACT
    # ----------------------------------------------------
    def update_contact(self, contact_id: str, properties: dict):
        url = f"{self.BASE_URL}/crm/v3/objects/contacts/{contact_id}"
        payload = {"properties": properties}

        r = requests.patch(url, json=payload, headers=self.headers)
        data = r.json()

        if "id" not in data:
            raise ValueError(f"Error updating contact: {data}")

        return data
