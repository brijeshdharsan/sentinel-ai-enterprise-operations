
import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash-lite"


def analyze_ticket(description: str):

    prompt = f"""
    You are Sentinel AI, an enterprise customer support intelligence system.

    Analyze this customer complaint:

    {description}

    Return ONLY valid JSON with these fields:
    {{
        "category": "Technical, Billing, Account, or General",
        "priority": "Low, Medium, High, or Critical",
        "sentiment": "Positive, Neutral, or Negative",
        "summary": "A short summary of the complaint"
    }}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return json.loads(response.text)
def generate_customer_reply(customer_name: str, description: str):

    prompt = f"""
    You are Sentinel AI, a professional customer support assistant.

    Customer name: {customer_name}
    Customer complaint: {description}

    Write a professional, empathetic customer support reply.

    Rules:
    - Address the customer by name.
    - Acknowledge their problem.
    - Apologize when appropriate.
    - Explain that the support team will investigate.
    - Do not promise refunds, compensation, or actions that are not confirmed.
    - Keep the reply clear and concise.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text.strip()

def answer_from_knowledge(question: str, context: str):

    prompt = f"""
You are Sentinel AI, an enterprise customer support assistant.

Answer the customer's question using ONLY the knowledge provided below.

If the answer is not available in the knowledge, clearly say:
"I couldn't find this information in the company knowledge base."

Knowledge:
{context}

Customer Question:
{question}

Provide a clear and professional answer.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text