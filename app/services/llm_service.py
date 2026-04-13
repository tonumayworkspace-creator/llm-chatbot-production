from openai import OpenAI
from app.core.config import settings
from app.core.prompts import SYSTEM_PROMPT

client = OpenAI(
    api_key=settings.OPENAI_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    default_headers={
        "HTTP-Referer": "http://localhost:8000",
        "X-Title": "LLM Chatbot Project"
    }
)


def stream_response(message: str, history: list):
    messages = []

    messages.append({
        "role": "system",
        "content": SYSTEM_PROMPT
    })

    for msg in history:
        messages.append({
            "role": msg.role,
            "content": msg.content
        })

    messages.append({
        "role": "user",
        "content": message
    })

    try:
        stream = client.chat.completions.create(
            model="openrouter/auto",
            messages=messages,
            temperature=0.7,
            stream=True,
        )

        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content

    except Exception as e:
        yield "⚠️ Error generating response. Please try again."