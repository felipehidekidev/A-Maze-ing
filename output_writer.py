
def caminho_para_direcoes(caminho: list[tuple[int, int]]) -> str:
    """
    Converte uma lista de coordenadas no caminho em letras N/E/S/W.

    Args:
        caminho: Lista de tuplos (x, y) do início ao fim.

    Returns:
        String com as direções separadas por espaço. Ex: "E E S S W"
    """
    direcoes = []
    for i in range(len(caminho) - 1):
        x1, y1 = caminho[i]
        x2, y2 = caminho[i + 1]

        dx = x2 - x1
        dy = y2 - y1

        if dx == 1:
            direcoes.append("E")
        elif dx == -1:
            direcoes.append("W")
        elif dy == 1:
            direcoes.append("S")
        elif dy == -1:
            direcoes.append("N")

    return " ".join(direcoes)


def escrever_output(
    grelha: list[list[int]],
    entry: tuple[int, int],
    exit_: tuple[int, int],
    caminho: list[tuple[int, int]],
    filepath: str,
) -> None:
    """
    Escreve o labirinto no ficheiro de output no formato hexadecimal.

    Args:
        grelha: Matriz 2D com os valores das células.
        entry: Coordenadas da entrada (x, y).
        exit_: Coordenadas da saída (x, y).
        caminho: Lista de coordenadas do caminho mais curto.
        filepath: Caminho do ficheiro de output.
    """
    try:
        with open(filepath, "w") as f:
            # 1. Escrever o labirinto linha a linha em hex
            for linha in grelha:
                f.write("".join(format(celula, 'X') for celula in linha) + "\n")

            # 2. Linha vazia separadora
            f.write("\n")

            # 3. Entrada, saída e caminho
            f.write(f"{entry[0]},{entry[1]}\n")
            f.write(f"{exit_[0]},{exit_[1]}\n")
            f.write(caminho_para_direcoes(caminho) + "\n")

        print(f"Labirinto guardado em '{filepath}'.")

    except OSError as e:
        print(f"Erro ao escrever o ficheiro '{filepath}': {e}")
        raise SystemExit(1)