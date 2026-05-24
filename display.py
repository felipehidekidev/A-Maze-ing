# display.py

import os
import random
from typing import Optional


# Cores ANSI disponíveis para as paredes
CORES_PAREDES = [
    "\033[37m",  # Branco
    "\033[31m",  # Vermelho
    "\033[32m",  # Verde
    "\033[33m",  # Amarelo
    "\033[34m",  # Azul
    "\033[35m",  # Magenta
    "\033[36m",  # Ciano
]
RESET = "\033[0m"
COR_CAMINHO = "\033[36m"  # Ciano para o caminho
COR_42 = "\033[33m"       # Amarelo para o "42"


def limpar_terminal() -> None:
    """Limpa o terminal."""
    os.system("cls" if os.name == "nt" else "clear")


def desenhar_colorido(
    grelha: list[list[int]],
    largura: int,
    altura: int,
    cor_parede: str,
    caminho_solucao: Optional[list[tuple[int, int]]] = None,
    celulas_42: Optional[set[tuple[int, int]]] = None,
    mostrar_caminho: bool = True,
) -> None:
    """
    Desenha o labirinto no terminal com cores ANSI.

    Args:
        grelha: Matriz 2D com os valores das células.
        largura: Largura do labirinto.
        altura: Altura do labirinto.
        cor_parede: Código ANSI da cor das paredes.
        caminho_solucao: Lista de coordenadas do caminho.
        celulas_42: Set de coordenadas do padrão '42'.
        mostrar_caminho: Se True, mostra o caminho.
    """
    altura_desenho = altura * 2 + 1
    largura_desenho = largura * 2 + 1
    bloco = [["#" for _ in range(largura_desenho)] for _ in range(altura_desenho)]

    for y in range(altura):
        for x in range(largura):
            cx = x * 2 + 1
            cy = y * 2 + 1
            bloco[cy][cx] = " "

            valor_celula = grelha[y][x]
            if (valor_celula & 1) == 0:
                bloco[cy - 1][cx] = " "
            if (valor_celula & 2) == 0:
                bloco[cy][cx + 1] = " "
            if (valor_celula & 4) == 0:
                bloco[cy + 1][cx] = " "
            if (valor_celula & 8) == 0:
                bloco[cy][cx - 1] = " "
    # verificar se os pontos foram escritos no bloco
    pontos = sum(1 for linha in bloco for celula in linha if "." in celula)

    # Pintar células do padrão "42"
    if celulas_42:
        for (x, y) in celulas_42:
            cx = x * 2 + 1
            cy = y * 2 + 1
            bloco[cy][cx] = f"{COR_42}█{RESET}"

    # Pintar caminho
    if mostrar_caminho and caminho_solucao:
        for i in range(len(caminho_solucao)):
            x, y = caminho_solucao[i]
            cx = x * 2 + 1
            cy = y * 2 + 1
            bloco[cy][cx] = f"{COR_CAMINHO}.{RESET}"
            if i < len(caminho_solucao) - 1:
                nx, ny = caminho_solucao[i + 1]
                ncx = cx + (nx - x)
                ncy = cy + (ny - y)
                bloco[ncy][ncx] = f"{COR_CAMINHO}.{RESET}"

    # Imprimir com cor das paredes
    for linha in bloco:
        resultado = ""
        for celula in linha:
            if celula == "#":
                resultado += f"{cor_parede}#{RESET}"
            elif celula == " ":
                resultado += " "
            else:
                resultado += celula  # já tem código ANSI (caminho ou 42)
        print(resultado)


def mostrar_menu(mostrar_caminho: bool, cor_atual: str) -> None:
    """Mostra o menu de controlos."""
    print("\n--- CONTROLOS ---")
    print("1 - Regenerar labirinto")
    print(f"2 - {'Esconder' if mostrar_caminho else 'Mostrar'} caminho")
    print("3 - Mudar cor das paredes (aleatório)")
    print("q - Sair")
    print("-----------------")
    print("Escolha: ", end="", flush=True)


def loop_interativo(
    config: object,
    grelha_inicial: list[list[int]],
    caminho_inicial: list[tuple[int, int]],
    celulas_42_inicial: set[tuple[int, int]],
) -> None:
    """
    Loop principal da interface interativa.

    Args:
        config: Objeto MazeConfig com as configurações.
        grelha_inicial: Grelha gerada inicialmente.
        caminho_inicial: Caminho inicial resolvido.
        celulas_42_inicial: Células do padrão '42' iniciais.
    """
    from maze import Labirinto
    from pattern42 import aplicar_42
    from output_writer import escrever_output

    grelha = grelha_inicial
    caminho = caminho_inicial
    celulas_42 = celulas_42_inicial
    mostrar_caminho = True
    cor_parede = CORES_PAREDES[0]  # Branco por defeito

    while True:
        limpar_terminal()
        desenhar_colorido(
            grelha=grelha,
            largura=config.width,        # type: ignore
            altura=config.height,        # type: ignore
            cor_parede=cor_parede,
            caminho_solucao=caminho,
            celulas_42=celulas_42,
            mostrar_caminho=mostrar_caminho,
        )
        mostrar_menu(mostrar_caminho, cor_parede)

        opcao = input().strip().lower()

        if opcao == "1":
            from maze import Labirinto
            from pattern42 import aplicar_42, calcular_celulas_42
            from output_writer import escrever_output

            celulas_42 = calcular_celulas_42(config.width, config.height)  # type: ignore
            caminho = []
            tentativas = 0

            while not caminho:
                mapa = Labirinto(largura=config.width, altura=config.height)  # type: ignore
                mapa.gerar(
                    config.entry[0], config.entry[1],  # type: ignore
                    seed=None,
                    celulas_bloqueadas=celulas_42,
                )
                aplicar_42(mapa.grelha, config.width, config.height)  # type: ignore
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
                    entry=config.entry,       # type: ignore
                    exit_=config.exit,        # type: ignore
                    caminho=caminho,
                    filepath=config.output_file,  # type: ignore
                )
                grelha = mapa.grelha
        elif opcao == "2":
            # Mostrar/Esconder caminho
            mostrar_caminho = not mostrar_caminho

        elif opcao == "3":
            # Mudar cor aleatória
            cor_parede = random.choice(CORES_PAREDES)

        elif opcao == "q":
            print("Até logo!")
            break