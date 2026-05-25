# a_maze_ing.py

import sys
from config_parser import parse_config
from mazegen.generator import Labirinto
from output_writer import escrever_output
from pattern42 import aplicar_42, calcular_celulas_42
from display import loop_interativo
from gui import loop_gui


def main() -> None:
    """Ponto de entrada do programa."""
    if len(sys.argv) != 2:
        print("Uso: python3 a_maze_ing.py config.txt")
        sys.exit(1)

    config = parse_config(sys.argv[1])

    print(f"A gerar labirinto {config.width}x{config.height}...")

    celulas_42 = calcular_celulas_42(config.width, config.height)

    caminho: list[tuple[int, int]] = []
    mapa = Labirinto(width=config.width, height=config.height)
    tentativas = 0
    seed_atual = config.seed

    while not caminho:
        # Reiniciar o mapa a cada tentativa
        mapa = Labirinto(width=config.width, height=config.height)
        mapa.gerar(
            config.entry[0], config.entry[1],
            seed=seed_atual,
            celulas_bloqueadas=celulas_42,
        )

        # Aplicar o padrão DEPOIS de gerar
        aplicar_42(mapa.grelha, config.width, config.height)

        caminho = mapa.resolver(
            config.entry[0], config.entry[1],
            config.exit[0],  config.exit[1]
        )

        tentativas += 1
        seed_atual = tentativas if seed_atual is not None else None

        if tentativas > 100:
            print("Erro: Não foi possível gerar labirinto válido após 100 tentativas.")
            sys.exit(1)

    print(f"Labirinto gerado em {tentativas} tentativa(s).")

    escrever_output(
        grelha=mapa.grelha,
        entry=config.entry,
        exit_=config.exit,
        caminho=caminho,
        filepath=config.output_file,
    )

    loop_gui(config, mapa.grelha, caminho, celulas_42)


if __name__ == "__main__":
    main()