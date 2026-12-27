"""
Gera as 3 peças do toca-discos do PyGirls Club em pixel art:
  toca-discos-base.svg   (a caixinha com o prato)
  toca-discos-disco.svg  (o vinil, que vai girar)
  toca-discos-braco.svg  (o braço, que vai se mexer)

Uso:  python3 gerar_toca_discos.py
Os arquivos aparecem na pasta "toca-discos" ao lado do script.
"""

import math
import os

from PIL import Image

# ---------------------------------------------------------------- paleta
CONTORNO = "#4a1280"
ROXO_VIVO = "#9b3fd6"
LILAS = "#c9a3ff"
ROSA_CHOQUE = "#ff1493"
CIANO = "#00e5ff"
BRANCO = "#ffffff"
PAREDE = "#ffd6f0"
PAREDE_SOMBRA = "#ffb3e3"
VINIL = "#2a1450"
VINIL_SULCO = "#43207a"
VINIL_BRILHO = "#7a4fc0"
VINIL_BORDA = "#1a0a33"

# posições combinadas entre as três peças (em pixels da grade da base)
BASE_LARGURA, BASE_ALTURA = 40, 32
DISCO_TAMANHO = 24
DISCO_X, DISCO_Y = 2, 4            # canto superior esquerdo do disco na base
PIVO_BASE = (33, 6)                # onde o braço gira, na base
BRACO_LARGURA, BRACO_ALTURA = 14, 26
PIVO_BRACO = (10, 3)               # onde o braço gira, dentro da própria peça


# ---------------------------------------------------------------- utilidades
def nova_grade(largura, altura):
    return [[None] * largura for _ in range(altura)]


def pixel(grade, x, y, cor):
    if 0 <= y < len(grade) and 0 <= x < len(grade[0]):
        grade[y][x] = cor


def caixa(grade, x0, y0, x1, y1, cor_contorno, cor_fundo):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if x in (x0, x1) and y in (y0, y1):
                continue
            borda = x in (x0, x1) or y in (y0, y1)
            pixel(grade, x, y, cor_contorno if borda else cor_fundo)


def distancia(x, y, centro_x, centro_y):
    """Distância do centro do pixel (x, y) até um ponto."""
    return math.hypot(x + 0.5 - centro_x, y + 0.5 - centro_y)


# ---------------------------------------------------------------- peças
def desenhar_disco():
    grade = nova_grade(DISCO_TAMANHO, DISCO_TAMANHO)
    centro = DISCO_TAMANHO / 2
    for y in range(DISCO_TAMANHO):
        for x in range(DISCO_TAMANHO):
            d = distancia(x, y, centro, centro)
            angulo = math.degrees(math.atan2(y + 0.5 - centro, x + 0.5 - centro))

            if d > 12:
                continue
            if d > 11:
                pixel(grade, x, y, VINIL_BORDA)
            elif d <= 1.2:
                pixel(grade, x, y, BRANCO)                  # furo central
            elif d <= 1.9:
                pixel(grade, x, y, CONTORNO)
            elif d <= 4.0:
                pixel(grade, x, y, ROSA_CHOQUE)             # etiqueta
                if 2.4 <= d <= 3.4 and -20 <= angulo <= 25:
                    pixel(grade, x, y, BRANCO)              # marquinha que mostra o giro
            elif d <= 4.7:
                pixel(grade, x, y, CONTORNO)
            else:
                faixa_do_sulco = int((d - 4.7) / 1.0) % 2
                cor = VINIL if faixa_do_sulco == 0 else VINIL_SULCO
                brilho_a = -65 <= angulo <= -35
                brilho_b = 115 <= angulo <= 145
                if (brilho_a or brilho_b) and 5.5 <= d <= 10.5:
                    cor = VINIL_BRILHO                      # reflexo de luz
                pixel(grade, x, y, cor)
    return grade


def desenhar_base():
    grade = nova_grade(BASE_LARGURA, BASE_ALTURA)

    # corpo da caixinha
    caixa(grade, 1, 1, 38, 30, CONTORNO, PAREDE)
    for y in range(26, 30):
        for x in range(2, 38):
            pixel(grade, x, y, PAREDE_SOMBRA)
    for x in range(3, 13):
        pixel(grade, x, 2, BRANCO)

    # pezinhos
    for x in (3, 4, 5, 6, 33, 34, 35, 36):
        pixel(grade, x, 31, CONTORNO)

    # buraco redondo onde o disco assenta
    centro_x = DISCO_X + DISCO_TAMANHO / 2
    centro_y = DISCO_Y + DISCO_TAMANHO / 2
    for y in range(BASE_ALTURA):
        for x in range(BASE_LARGURA):
            d = distancia(x, y, centro_x, centro_y)
            if d <= 12.4:
                pixel(grade, x, y, LILAS)
            elif d <= 13.0:
                pixel(grade, x, y, CONTORNO)

    # pedestal onde o braço gira
    for y in range(BASE_ALTURA):
        for x in range(BASE_LARGURA):
            d = distancia(x, y, *PIVO_BASE)
            if d <= 2.6:
                pixel(grade, x, y, LILAS)
            elif d <= 3.6:
                pixel(grade, x, y, CONTORNO)

    # alavanca decorativa na lateral
    for y in range(12, 23):
        pixel(grade, 36, y, CONTORNO)
    for x in range(35, 38):
        for y in (16, 17):
            pixel(grade, x, y, ROSA_CHOQUE)
    return grade


def desenhar_braco():
    grade = nova_grade(BRACO_LARGURA, BRACO_ALTURA)

    # haste do braço
    for y in range(5, 22):
        pixel(grade, 8, y, CONTORNO)
        pixel(grade, 9, y, BRANCO)
        pixel(grade, 10, y, BRANCO)
        pixel(grade, 11, y, CONTORNO)

    # cabeça com a agulha
    caixa(grade, 7, 20, 12, 25, CONTORNO, ROSA_CHOQUE)
    pixel(grade, 9, 22, BRANCO)

    # eixo de giro
    for y in range(BRACO_ALTURA):
        for x in range(BRACO_LARGURA):
            d = distancia(x, y, *PIVO_BRACO)
            if d <= 2.2:
                pixel(grade, x, y, CIANO)
            elif d <= 3.2:
                pixel(grade, x, y, CONTORNO)
    return grade


# ---------------------------------------------------------------- saída
def para_svg(grade, escala_padrao=4):
    altura = len(grade)
    largura = len(grade[0])
    retangulos = []
    for y, linha in enumerate(grade):
        x = 0
        while x < largura:
            cor = linha[x]
            if cor is None:
                x += 1
                continue
            inicio = x
            while x < largura and linha[x] == cor:
                x += 1
            retangulos.append(
                f'<rect x="{inicio}" y="{y}" width="{x - inicio}" height="1" fill="{cor}"/>'
            )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" '
        f'width="{largura * escala_padrao}" height="{altura * escala_padrao}" '
        f'shape-rendering="crispEdges">' + "".join(retangulos) + "</svg>"
    )


def para_imagem(grade, escala):
    altura = len(grade)
    largura = len(grade[0])
    imagem = Image.new("RGBA", (largura * escala, altura * escala), (0, 0, 0, 0))
    pixels = imagem.load()
    for y, linha in enumerate(grade):
        for x, cor in enumerate(linha):
            if cor:
                r, g, b = int(cor[1:3], 16), int(cor[3:5], 16), int(cor[5:7], 16)
                for dy in range(escala):
                    for dx in range(escala):
                        pixels[x * escala + dx, y * escala + dy] = (r, g, b, 255)
    return imagem


def montar_cena(base, disco, braco, escala, angulo_do_braco):
    """Junta as peças como o CSS vai juntar, para conferir o resultado."""
    cena = para_imagem(base, escala)
    cena.alpha_composite(para_imagem(disco, escala), (DISCO_X * escala, DISCO_Y * escala))

    camada_braco = Image.new("RGBA", cena.size, (0, 0, 0, 0))
    pos_x = (PIVO_BASE[0] - PIVO_BRACO[0]) * escala
    pos_y = (PIVO_BASE[1] - PIVO_BRACO[1]) * escala
    camada_braco.alpha_composite(para_imagem(braco, escala), (pos_x, pos_y))
    centro_giro = (PIVO_BASE[0] * escala, PIVO_BASE[1] * escala)
    # no CSS o ângulo positivo é horário; no Pillow, anti-horário
    camada_braco = camada_braco.rotate(-angulo_do_braco, center=centro_giro, resample=Image.BICUBIC)
    cena.alpha_composite(camada_braco)
    return cena


def gerar(pasta_saida):
    os.makedirs(pasta_saida, exist_ok=True)
    pecas = {
        "toca-discos-base": desenhar_base(),
        "toca-discos-disco": desenhar_disco(),
        "toca-discos-braco": desenhar_braco(),
    }
    for nome, grade in pecas.items():
        with open(os.path.join(pasta_saida, f"{nome}.svg"), "w", encoding="utf-8") as arquivo:
            f = arquivo
            f.write(para_svg(grade))

    escala = 8
    parado = montar_cena(
        pecas["toca-discos-base"], pecas["toca-discos-disco"], pecas["toca-discos-braco"], escala, 0
    )
    tocando = montar_cena(
        pecas["toca-discos-base"], pecas["toca-discos-disco"], pecas["toca-discos-braco"], escala, 33
    )
    margem = 30
    folha = Image.new("RGBA", (parado.width * 2 + margem * 3, parado.height + margem * 2), "#f4e6ff")
    folha.alpha_composite(parado, (margem, margem))
    folha.alpha_composite(tocando, (parado.width + margem * 2, margem))
    folha.convert("RGB").save(os.path.join(pasta_saida, "previa-toca-discos.png"))
    print("Gerados:", ", ".join(pecas.keys()))


if __name__ == "__main__":
    pasta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "toca-discos")
    gerar(pasta)
