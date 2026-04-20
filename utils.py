import os
from groq import Groq
from rag_utils import retrieve
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

chat_history = []

def get_rag_response(user_input: str):
    context = retrieve(user_input)

    chat_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": f"Answer using this context: {context}"},
            *chat_history
        ]
    )

    reply = response.choices[0].message.content
    chat_history.append({"role": "assistant", "content": reply})

    return reply