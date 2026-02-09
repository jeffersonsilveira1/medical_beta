# ~/medical_beta/services/ocr_camera.py

import cv2
import pytesseract
from PIL import Image
import tempfile
import os

def read_text_from_camera() -> str:
    """Captura imagem da câmera e faz OCR para extrair texto"""
    cap = cv2.VideoCapture(0)  # 0 = câmera padrão

    if not cap.isOpened():
        return "Não foi possível acessar a câmera."

    print("Aponte o exame para a câmera e pressione 's' para capturar.")
    texto_extraido = ""
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Aponte o exame e pressione S", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("s"):
            # Salva frame temporariamente
            with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as f:
                img_path = f.name
            cv2.imwrite(img_path, frame)

            # OCR com pytesseract
            img = Image.open(img_path)
            texto_extraido = pytesseract.image_to_string(img, lang="por")
            os.remove(img_path)
            break
        elif key == ord("q"):
            texto_extraido = "Captura cancelada."
            break

    cap.release()
    cv2.destroyAllWindows()
    return texto_extraido
