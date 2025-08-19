import cv2
import numpy as np

def zoomIn(imagem):
    altura, largura = imagem.shape[:2] 
    
    alturaNova = altura * 2
    larguraNova = largura * 2
    
    matrizNova = np.zeros((alturaNova, larguraNova, imagem.shape[2]), dtype=imagem.dtype)
    
    matrizNova[::2, ::2] = imagem
    
    matrizNova[1::2, ::2] = imagem  
    matrizNova[::2, 1::2] = imagem  
    matrizNova[1::2, 1::2] = imagem 
    
    return matrizNova

def main():
    img = cv2.imread("./resenha.jpeg")
    if img is None:
        print("Erro ao carregar a imagem")
        return
    
    imgAmpliada = zoomIn(img)
    cv2.imwrite("./ampliada.jpeg", imgAmpliada)

if __name__ == "__main__":
    main()