import numpy as np
from PIL import Image

def desenhaCirculo(f, center, radius, g):
    cx, cy = center
    for x in range(int(cx - radius), int(cx + radius) + 1):
        for y in range(int(cy - radius), int(cy + radius) + 1):
            if (x - cx)**2 + (y - cy)**2 <= radius**2:
                if 0 <= y < f.shape[0] and 0 <= x < f.shape[1]:
                    f[y, x] = g

def desenhaReta(f, p, q, g):
    x1, y1 = p
    x2, y2 = q
    
    dx = x2 - x1
    dy = y2 - y1
    
    # Define quantos passos daremos (o maior caminho)
    passos = max(abs(dx), abs(dy))
    
    if passos == 0: return
    
    x_inc = dx / passos
    y_inc = dy / passos
    
    x, y = x1, y1
    for _ in range(int(passos) + 1):
        # Pintamos o pixel arredondando para o inteiro mais próximo
        f[round(y), round(x)] = g
        x += x_inc
        y += y_inc

def passo3():
    # Inicializa a matriz em branco
    f = np.full((201, 201), 255, dtype='uint8')
    
    # Definição das coordenadas vetoriais do Passo 1
    # Multiplicamos por 200 (coordenada máxima de uma grade 201x201)
    
    # Reta Preta
    desenhaReta(f, (round(0.2*200), round(0.3*200)), (round(0.8*200), round(0.7*200)), 0)
    
    # Reta Cinza Escuro
    desenhaReta(f, (round(0.8*200), round(0.3*200)), (round(0.2*200), round(0.7*200)), 75)
    
    #  Círculo Cinza Claro
    desenhaCirculo(f, (round(0.5*200), round(0.5*200)), round(0.3*200), 230)
    
    # Salva a imagem final
    Image.fromarray(f).save("cgpi1_passo3.png")
    print("Passo 3 concluído: Imagem matricial completa gerada.")

passo3()