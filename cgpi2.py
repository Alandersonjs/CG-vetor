import numpy as np
from PIL import Image

def desenhaCirculo(f, c, r, g):
    xc, yc = c
    altura, largura = f.shape # 201, 201
    
    # Percorre a grade de pixels
    for y in range(altura):
        for x in range(largura):
            # Equação da circunferência
            if (x - xc)**2 + (y - yc)**2 <= r**2:
                f[y, x] = g

def passo2():
    # matriz 201x201 preenchida com 255 (branco)
    # uint8 garante valores de 0 a 255 (1 byte por pixel)
    f = np.full((201, 201), 255, dtype='uint8')
    
    # Desenha o círculo cinza claro (g=230)
    desenhaCirculo(f, (100, 100), 60, 230)
    
    # Salva o resultado
    img = Image.fromarray(f)
    img.save("cgpi1_passo2.png")
    print("Passo 2 concluído: Círculo matricial gerado.")

passo2()