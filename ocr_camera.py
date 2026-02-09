import cv2
import pytesseract
from PIL import Image
import os

def capturar_e_ler_exame(camera_index=0):
    """
    Captura a imagem da câmera e faz OCR (leitura de texto)
    """
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        return "Não foi possível acessar a câmera."

    print("Aponte o exame para a câmera e pressione 's' para capturar.")
    while True:
        ret, frame = cap.read()
        if not ret:
            continue
        cv2.imshow("Aponte o exame e pressione S", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("s"):  # Pressione S para capturar
            img_name = "exame_capturado.png"
            cv2.imwrite(img_name, frame)
            break

    cap.release()
    cv2.destroyAllWindows()

    # OCR
    texto = pytesseract.image_to_string(Image.open(img_name), lang="por")
    return texto

if __name__ == "__main__":
    resultado = capturar_e_ler_exame()
    print("Texto extraído do exame:\n")
    print(resultado)
