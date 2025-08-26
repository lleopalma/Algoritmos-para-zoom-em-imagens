from PIL import Image

# Vizinho mais próximo para zoom_out
def zoom_media(imagem, fator):

    # São definidos as proporções da imagem original
    largura_atual, altura_atual = imagem.size

    # A altura e a largura são definidas pelo fator de redução
    largura_nova = largura_atual // fator
    altura_nova = altura_atual // fator

    # Uma nova matriz é criada com as novas medições
    imagem_nova = Image.new(imagem.mode, (largura_nova, altura_nova))

    # Há uma iteração em toda imagem orginal
    for y in range(altura_nova):
        for x in range(largura_nova):
            # Defina-se a soma como zero
            soma = 0

            # Um bloco de tamanho fator por fator é definido, então ele é mapeiado, somando valor
            for aux_y in range(fator):
                for aux_x in range(fator):
                    soma += imagem.getpixel((x*fator + aux_x, y*fator + aux_y))

            # Após tomar a média todos os valores do bloco, ele é colocado na posição (x,y)
            media = soma / (fator*fator)
            imagem_nova.putpixel((x,y), int(media))

    return imagem_nova

img = Image.open("ampliada.jpeg")

img_alterada = zoom_media(img, 2)

img_alterada.save("Imagem_reduzida.jpeg")
