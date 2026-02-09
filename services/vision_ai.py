# services/vision_ai.py
from openai import OpenAI
import base64

client = OpenAI()

def analyze_image(image_path: str) -> str:
    with open(image_path, "rb") as img:
        b64 = base64.b64encode(img.read()).decode()

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Analise este exame médico:"},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}
                ]
            }
        ]
    )

    return response.choices[0].message.content
