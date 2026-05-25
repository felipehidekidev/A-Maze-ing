# gui.py

import sys
import random
import pygame
from typing import Optional


# Cores
COR_FUNDO = (15, 15, 25)
COR_PAREDE = (0, 200, 255)
COR_CAMINHO = (255, 100, 0)
COR_42 = (255, 215, 0)
COR_ENTRADA = (0, 255, 100)
COR_SAIDA = (255, 50, 50)

CORES_PAREDES_DISPONIVEIS = [
    (0, 200, 255),    # Ciano
    (255, 50, 50),    # Vermelho
    (50, 255, 50),    # Verde
    (255, 215, 0),    # Amarelo
    (200, 50, 255),   # Roxo
    (255, 150, 0),    # Laranja
    (255, 255, 255),  # Branco
]

TAMANHO_CELULA = 28
ESPESSURA_PAREDE = 2


def desenhar_labirinto(
    surface: pygame.Surface,
    grelha: list[list[int]],
    largura: int,
    altura: int,
    offset_x: int,
    offset_y: int,
    cor_parede: tuple[int, int, int],
    caminho: Optional[list[tuple[int, int]]],
    celulas_42: Optional[set[tuple[int, int]]],
    mostrar_caminho: bool,
    entry: tuple[int, int],
    exit_: tuple[int, int],
) -> None:
    """Desenha o labirinto na surface do pygame."""

    surface.fill(COR_FUNDO)

    # Desenhar caminho
    if mostrar_caminho and caminho:
        for (x, y) in caminho:
            rect = pygame.Rect(
                offset_x + x * TAMANHO_CELULA + ESPESSURA_PAREDE,
                offset_y + y * TAMANHO_CELULA + ESPESSURA_PAREDE,
                TAMANHO_CELULA - ESPESSURA_PAREDE * 2,
                TAMANHO_CELULA - ESPESSURA_PAREDE * 2,
            )
            pygame.draw.rect(surface, COR_CAMINHO, rect)

    # Desenhar células do "42"
    if celulas_42:
        for (x, y) in celulas_42:
            rect = pygame.Rect(
                offset_x + x * TAMANHO_CELULA + ESPESSURA_PAREDE,
                offset_y + y * TAMANHO_CELULA + ESPESSURA_PAREDE,
                TAMANHO_CELULA - ESPESSURA_PAREDE * 2,
                TAMANHO_CELULA - ESPESSURA_PAREDE * 2,
            )
            pygame.draw.rect(surface, COR_42, rect)

    # Desenhar paredes
    for y in range(altura):
        for x in range(largura):
            valor = grelha[y][x]
            px = offset_x + x * TAMANHO_CELULA
            py = offset_y + y * TAMANHO_CELULA
            tc = TAMANHO_CELULA

            # Norte
            if valor & 1:
                pygame.draw.line(surface, cor_parede,
                    (px, py), (px + tc, py), ESPESSURA_PAREDE)
            # Este
            if valor & 2:
                pygame.draw.line(surface, cor_parede,
                    (px + tc, py), (px + tc, py + tc), ESPESSURA_PAREDE)
            # Sul
            if valor & 4:
                pygame.draw.line(surface, cor_parede,
                    (px, py + tc), (px + tc, py + tc), ESPESSURA_PAREDE)
            # Oeste
            if valor & 8:
                pygame.draw.line(surface, cor_parede,
                    (px, py), (px, py + tc), ESPESSURA_PAREDE)

    # Desenhar entrada e saída
    ex, ey = entry
    pygame.draw.rect(surface, COR_ENTRADA, pygame.Rect(
        offset_x + ex * TAMANHO_CELULA + 4,
        offset_y + ey * TAMANHO_CELULA + 4,
        TAMANHO_CELULA - 8, TAMANHO_CELULA - 8,
    ))

    sx, sy = exit_
    pygame.draw.rect(surface, COR_SAIDA, pygame.Rect(
        offset_x + sx * TAMANHO_CELULA + 4,
        offset_y + sy * TAMANHO_CELULA + 4,
        TAMANHO_CELULA - 8, TAMANHO_CELULA - 8,
    ))


def mostrar_legenda(
    surface: pygame.Surface,
    font: pygame.font.Font,
    mostrar_caminho: bool,
    cor_parede: tuple[int, int, int],
    y_inicio: int,
) -> None:
    """Mostra a legenda com os controlos."""
    controlos = [
        "R - Regenerar labirinto",
        f"P - {'Esconder' if mostrar_caminho else 'Mostrar'} caminho",
        "C - Mudar cor das paredes",
        "ESC - Sair",
    ]
    for i, texto in enumerate(controlos):
        surface.blit(font.render(texto, True, (180, 180, 180)),
                     (10, y_inicio + i * 22))


def loop_gui(
    config: object,
    grelha_inicial: list[list[int]],
    caminho_inicial: list[tuple[int, int]],
    celulas_42_inicial: set[tuple[int, int]],
) -> None:
    """
    Loop principal da interface gráfica pygame.

    Args:
        config: Objeto MazeConfig com as configurações.
        grelha_inicial: Grelha gerada inicialmente.
        caminho_inicial: Caminho inicial resolvido.
        celulas_42_inicial: Células do padrão '42'.
    """
    from mazegen.generator import Labirinto
    from pattern42 import aplicar_42, calcular_celulas_42
    from output_writer import escrever_output

    pygame.init()
    font = pygame.font.Font(None, 20)

    largura = config.width       # type: ignore
    altura = config.height       # type: ignore

    offset_x = 20
    offset_y = 20
    largura_janela = offset_x * 2 + largura * TAMANHO_CELULA
    altura_janela = offset_y * 2 + altura * TAMANHO_CELULA + 100

    screen = pygame.display.set_mode((largura_janela, altura_janela))
    pygame.display.set_caption("A-Maze-ing | 42")
    clock = pygame.time.Clock()

    grelha = grelha_inicial
    caminho = caminho_inicial
    celulas_42 = celulas_42_inicial
    mostrar_caminho = True
    cor_parede = CORES_PAREDES_DISPONIVEIS[0]

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

                elif event.key == pygame.K_p:
                    mostrar_caminho = not mostrar_caminho

                elif event.key == pygame.K_c:
                    cor_parede = random.choice(CORES_PAREDES_DISPONIVEIS)

                elif event.key == pygame.K_r:
                    # Regenerar
                    celulas_42 = calcular_celulas_42(largura, altura)
                    caminho = []
                    tentativas = 0
                    while not caminho:
                        mapa = Labirinto(width=largura, height=altura)
                        mapa.gerar(
                            config.entry[0], config.entry[1],  # type: ignore
                            seed=None,
                            celulas_bloqueadas=celulas_42,
                        )
                        aplicar_42(mapa.grelha, largura, altura)
                        caminho = mapa.resolver(
                            config.entry[0], config.entry[1],  # type: ignore
                            config.exit[0], config.exit[1]     # type: ignore
                        )
                        tentativas += 1
                        if tentativas > 100:
                            break
                    if caminho:
                        escrever_output(
                            grelha=mapa.grelha,
                            entry=config.entry,           # type: ignore
                            exit_=config.exit,            # type: ignore
                            caminho=caminho,
                            filepath=config.output_file,  # type: ignore
                        )
                        grelha = mapa.grelha

        desenhar_labirinto(
            screen, grelha, largura, altura,
            offset_x, offset_y, cor_parede,
            caminho, celulas_42, mostrar_caminho,
            config.entry, config.exit,  # type: ignore
        )

        y_legenda = offset_y + altura * TAMANHO_CELULA + 10
        mostrar_legenda(screen, font, mostrar_caminho, cor_parede, y_legenda)

        pygame.display.flip()
        clock.tick(60)