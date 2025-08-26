from PIL import Image

# Vizinho mais próximo para zoom_out
def zoom_out_NN(imagem, fator):

    # São definidos as proporções da imagem original
    largura_atual, altura_atual = imagem.size

    # A altura e a largura são definidas pelo fator de redução
    largura_nova = largura_atual // fator
    altura_nova = altura_atual // fator

    # Uma nova matriz é criada com as novas medições
    imagem_nova = Image.new(imagem.mode, (largura_nova, altura_nova))

    # Há uma iteração em toda imagem orginal, cada pixel da imagem é multiplicado pelo fator e colocado na
    # na posição correspondente à iteração
    for y in range(altura_nova):
        for x in range(largura_nova):
            px = imagem.getpixel((fator * x, fator * y))
            imagem_nova.putpixel((x,y), px)

    return imagem_nova

img = Image.open("imagem.jpg")

img_alterada = zoom_out_NN(img, 3)

img_alterada.save("Imagem_reduzida.jpg")