# pattern42.py

# Template do "42" — 1 = célula fechada, 0 = célula normal
# 5 linhas x 9 colunas (4 para o '4', 1 de espaço, 4 para o '2')
PADRAO_42 = [
    [1, 0, 1, 0, 0, 1, 1, 0],
    [1, 0, 1, 0, 0, 0, 1, 0],
    [1, 1, 1, 0, 0, 1, 1, 0],
    [0, 0, 1, 0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 1, 1, 0],
]

ALTURA_PADRAO = len(PADRAO_42)        # 5
LARGURA_PADRAO = len(PADRAO_42[0])    # 9


def calcular_celulas_42(
    largura: int, altura: int
) -> set[tuple[int, int]]:
    """
    Calcula as coordenadas das células do padrão '42' sem aplicar.

    Args:
        largura: Largura do labirinto.
        altura: Altura do labirinto.

    Returns:
        Set de coordenadas (x, y) ou set vazio se labirinto pequeno demais.
    """

    if largura < LARGURA_PADRAO + 4 or altura < ALTURA_PADRAO + 4:
        return set()

    x_inicio = (largura - LARGURA_PADRAO) // 2
    y_inicio = (altura - ALTURA_PADRAO) // 2

    celulas: set[tuple[int, int]] = set()
    for py in range(ALTURA_PADRAO):
        for px in range(LARGURA_PADRAO):
            if PADRAO_42[py][px] == 1:
                celulas.add((x_inicio + px, y_inicio + py))
    return celulas


def aplicar_42(
    grelha: list[list[int]],
    largura: int,
    altura: int,
) -> set[tuple[int, int]]:
    """
    Aplica o padrão '42' na grelha e devolve as células afetadas.

    Args:
        grelha: Matriz 2D com os valores das células.
        largura: Largura do labirinto.
        altura: Altura do labirinto.

    Returns:
        Set de coordenadas das células do padrão.
    """
    celulas_42 = calcular_celulas_42(largura, altura)

    if not celulas_42:
        print(
            f"Aviso: Labirinto demasiado pequeno para o padrão '42' "
            f"(mínimo {LARGURA_PADRAO + 4}x{ALTURA_PADRAO + 4})."
        )
        return set()

    for (cx, cy) in celulas_42:
        grelha[cy][cx] = 0xF


    direcoes = {
        'N': (0, -1, 0b0001, 0b0100),
        'E': (1,  0, 0b0010, 0b1000),
        'S': (0,  1, 0b0100, 0b0001),
        'W': (-1, 0, 0b1000, 0b0010),
    }

    for (cx, cy) in celulas_42:
        for _, (dx, dy, _, bit_vizinho) in direcoes.items():
            nx, ny = cx + dx, cy + dy
  
            if (
                0 <= nx < largura
                and 0 <= ny < altura
                and (nx, ny) not in celulas_42
            ):
  
                grelha[ny][nx] |= bit_vizinho

    return celulas_42