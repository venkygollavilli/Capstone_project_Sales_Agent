# src/agent/agent_runner.py

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence

from src.agent.prompts import INTENT_PROMPT
from src.agent.utils import safe_parse_json

from src.langchain_tools.hubspot_tool import (
    get_contact,
    create_contact,
    update_contact
)
from src.langchain_tools.email_tool import send_email


# --- Initialize LLM ---
llm = ChatGroq(
    temperature=0,
    model="llama-3.1-8b-instant"
)

# Intent chain
intent_prompt = PromptTemplate(
    template=INTENT_PROMPT,
    input_variables=["user_input"]
)

intent_chain = RunnableSequence(intent_prompt | llm)


def handle_user_input(user_input: str):
    # 1. Detect intent using LLM
    intent_output = intent_chain.invoke({"user_input": user_input})
    parsed = safe_parse_json(intent_output.content)

    intent = parsed.get("intent")
    fields = parsed.get("fields", {})

    print("DEBUG fields from LLM:", fields)

    if not intent:
        return "Sorry, I couldn't understand your request. Please rephrase."

    # 2. Route to correct HubSpot tool
    if intent == "get_contact":
        email = fields.get("email")
        if not email:
            return "Please provide an email to fetch contact."
        return get_contact.run(email)

    elif intent == "create_contact":
        return create_contact.run(fields)



    elif intent == "update_contact":
        email = fields.get("email")
        if not email:
            return "Please provide an email to update contact."

        updates = fields.copy()
        updates.pop("email", None)
        return update_contact.run(fields)



    elif intent == "draft_email":
        email = fields.get("email")
        name = fields.get("firstname", "there")

        if not email:
            return "Email address is required to send email."

        subject = f"Following up, {name}"
        body = (
            f"Hi {name},\n\n"
            "Just following up on our recent discussion.\n\n"
            "Best regards,\nSales Team"
        )

        return send_email.run({
            "to_email": email,
            "subject": subject,
            "body": body
        })

    return "Sorry, I could not understand your request."
