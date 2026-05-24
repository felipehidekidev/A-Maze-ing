# a_maze_ing.py

import sys
from config_parser import parse_config
from maze import Labirinto
from output_writer import escrever_output


def main() -> None:
    """Ponto de entrada do programa."""
    if len(sys.argv) != 2:
        print("Uso: python3 a_maze_ing.py config.txt")
        sys.exit(1)

    config = parse_config(sys.argv[1])

    print(f"A gerar labirinto {config.width}x{config.height}...")

    mapa = Labirinto(largura=config.width, altura=config.height)
    mapa.gerar(config.entry[0], config.entry[1], seed=config.seed)

    caminho = mapa.resolver(
        config.entry[0], config.entry[1],
        config.exit[0],  config.exit[1]
    )

    # Escrever ficheiro hex
    escrever_output(
        grelha=mapa.grelha,
        entry=config.entry,
        exit_=config.exit,
        caminho=caminho,
        filepath=config.output_file,
    )

    # Mostrar no terminal
    mapa.desenhar(caminho_solucao=caminho)


if __name__ == "__main__":
    main()