import cairo

WIDTH, HEIGHT = 256, 256

def criaImagemVetorial():
    v = cairo.SVGSurface("cgpi1.svg", WIDTH, HEIGHT)
    context = cairo.Context(v)
    context.scale(WIDTH, HEIGHT)
    context.set_source_rgb(0, 0, 0) 
    context.set_line_width(0.02)   
    context.move_to(0.2, 0.3)
    context.line_to(0.8, 0.7)
    context.stroke()    
    context.set_source_rgb(0.3, 0.3, 0.3) 
    context.move_to(0.8, 0.3)
    context.line_to(0.2, 0.7)
    context.stroke()     
    context.set_source_rgb(0.8, 0.8, 0.8) # Cinza claro
    # arc(xc, yc, raio, angulo_inicial, angulo_final)
    context.arc(0.5, 0.5, 0.3, 0, 2 * 3.14159)
    context.stroke()
    return v   

def passo1():
    # Chama a função
    superficie = criaImagemVetorial()
    
    # Salva em PNG
    superficie.write_to_png("cgpi1.png")
    print("Arquivos cgpi1.svg e cgpi1.png gerados com sucesso!")

# Execução
passo1()