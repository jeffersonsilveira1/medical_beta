# main.py
from fastapi import FastAPI, UploadFile, File
import uuid, os

from services.speech_to_text import speech_to_text
from services.text_to_speech import text_to_speech
from services.vision_ai import analyze_image
from services.core_brain import core_brain

app = FastAPI(title="Medical Beta Galaxy")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/galaxy")
async def galaxy(audio: UploadFile = File(None), image: UploadFile = File(None)):
    audio_text = ""
    vision_text = ""

    if audio:
        audio_path = f"{UPLOAD_DIR}/{uuid.uuid4()}_{audio.filename}"
        with open(audio_path, "wb") as f:
            f.write(await audio.read())
        audio_text = speech_to_text(audio_path)

    if image:
        image_path = f"{UPLOAD_DIR}/{uuid.uuid4()}_{image.filename}"
        with open(image_path, "wb") as f:
            f.write(await image.read())
        vision_text = analyze_image(image_path)

    final_text = core_brain(audio_text, vision_text)
    audio_response = text_to_speech(final_text)

    return {
        "texto_interpretado": audio_text,
        "analise_imagem": vision_text,
        "resposta": final_text,
        "audio_resposta": audio_response
    }
