# Sales Agent Success Criteria

## 1. Intent Detection Accuracy

**Success Criterion:** The Sales Agent must correctly interpret the user’s intent in ≥ 90% of 10 test cases.

**Intent types include:**

* get_contact
* create_contact
* update_contact
* draft_email
* summarize_contact (optional)

---

## 2. Contact Creation Works Correctly

**Success Criterion:** When the user provides a name + email, the agent should:

* Correctly parse firstname, lastname, and email
* Store the contact in the mock CRM
* Return a unique contact ID
* Never create duplicates unless explicitly instructed

---

## 3. Contact Retrieval Works Correctly

**Success Criterion:** When the user queries a known email address, the agent must:

* Retrieve the correct contact from CRM
* Display formatted details clearly
* Return "Contact not found" for unknown emails

---

## 4. Contact Updating Works Correctly

**Success Criterion:** When the user updates a record, the agent must:

* Fetch the existing contact correctly
* Update only the provided fields
* Return a confirmation message
* Handle missing emails gracefully (e.g., "Contact not found, cannot update.")

---

## 5. Email Drafting Must Produce a Professional Message

**Success Criterion:** Given a contact email, the agent must:

* Generate a subject line
* Use a polite greeting (firstname preferred)
* Create a clean, professional body message
* Avoid hallucinating information

---

## 6. JSON Parsing Must Never Break the Agent

**Success Criterion:** The agent must:

* Always parse the LLM output safely
* Never throw exceptions due to malformed JSON
* Fall back to default messages when parsing fails

---

## 7. The Agent Must Not Crash During Any Test

**Success Criterion:** Across all test cases:

* The agent must run without runtime errors
* Always return a readable response
* Avoid unhandled exceptions

---

## 8. Usability Success Criteria

The agent must:

* Respond within 1–2 seconds (Groq ensures fast responses)
* Ask for missing information when needed
* Work consistently across repeated prompts
* Maintain concise, readable responses
