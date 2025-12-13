# src/tools/hubspot_wrapper.py
from typing import Optional, Dict, Any
import uuid

class MockHubSpotWrapper:
    """
    This is a simple in-memory mock CRM database.
    It behaves similar to HubSpot but stores data only while program runs.
    """

    def __init__(self):
        # store contacts like: {contact_id: {properties}}
        self._contacts = {}

    def get_contact_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """
        Search for a contact by email.
        Returns contact dict or None if not found.
        """
        for cid, props in self._contacts.items():
            if props.get("email") == email:
                return {"id": cid, "properties": props}
        return None

    def create_contact(self, properties: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a new contact.
        Assign a random UUID as ID.
        """
        cid = str(uuid.uuid4())
        self._contacts[cid] = properties.copy()
        return {"id": cid, "properties": properties}

    def update_contact(self, contact_id: str, properties: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update an existing contact.
        """
        if contact_id not in self._contacts:
            raise ValueError("Contact not found")

        # update existing fields
        self._contacts[contact_id].update(properties)
        return {"id": contact_id, "properties": self._contacts[contact_id]}
