# services/core_brain.py
from openai import OpenAI
client = OpenAI()

def core_brain(text: str, vision: str = "") -> str:
    prompt = f"""
Você é um assistente médico inteligente.

Texto do paciente:
{text}

Dados visuais:
{vision}

Forneça uma resposta clara, humana e técnica.
"""

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
