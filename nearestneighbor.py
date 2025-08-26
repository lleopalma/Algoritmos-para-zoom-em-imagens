from PIL import Image

def zoomIn(imagem):
    # Obter as dimensões da imagem
    largura, altura = imagem.size
    
    # Criar uma nova imagem em escala de cinza com o dobro das dimensões
    larguraNova = largura * 2
    alturaNova = altura * 2
    imagemNova = Image.new('L', (larguraNova, alturaNova))  # 'L' significa imagem em escala de cinza

    # Preencher a nova imagem com os valores duplicados da original
    for i in range(altura):
        for j in range(largura):
            cor = imagem.getpixel((j, i))  # Pega o valor do pixel (intensidade de cinza)
            imagemNova.putpixel((2 * j, 2 * i), cor)
            imagemNova.putpixel((2 * j + 1, 2 * i), cor)
            imagemNova.putpixel((2 * j, 2 * i + 1), cor)
            imagemNova.putpixel((2 * j + 1, 2 * i + 1), cor)
    
    return imagemNova

def main():
    try:
        # Carregar a imagem em escala de cinza
        img = Image.open("./resenha.jpeg").convert('L')  # Converte para escala de cinza
        
        # Aplicar o zoom
        imgAmpliada = zoomIn(img)
        
        # Salvar a imagem ampliada
        imgAmpliada.save("./ampliada_cinza.jpeg")
        print("Imagem ampliada em escala de cinza salva com sucesso!")
    except Exception as e:
        print(f"Erro ao carregar ou processar a imagem: {e}")

if __name__ == "__main__":
    main()
