from PIL import Image

def pixel_replicate(img_path, fator):
    # Abre a imagem
    img = Image.open(img_path).convert("L")  
    largura, altura = img.size
    pixels = img.load()

    # Nova imagem com tamanho ampliado
    nova = Image.new("L", (largura * fator, altura * fator))
    nova_pixels = nova.load()

    for y in range(altura):
        for x in range(largura):
            cor = pixels[x, y]
            # Replicar em bloco
            for dy in range(fator):
                for dx in range(fator):
                    nova_pixels[x*fator + dx, y*fator + dy] = cor

    return nova

# Exemplo de uso
img_zoom = pixel_replicate("resenha.jpeg", 4)
img_zoom.show()
