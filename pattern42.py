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


def aplicar_42(grelha: list[list[int]], largura: int, altura: int) -> bool:
    """
    Aplica o padrão '42' centrado no labirinto.
    As células do padrão ficam totalmente fechadas (valor 0xF).
    As células vizinhas são atualizadas para manter coerência das paredes.

    Args:
        grelha: Matriz 2D com os valores das células.
        largura: Largura do labirinto em células.
        altura: Altura do labirinto em células.

    Returns:
        True se o padrão foi aplicado, False se o labirinto é demasiado pequeno.
    """
    # 1. Verificar se o labirinto é grande o suficiente
    # Margem de 2 células de cada lado para não colidir com bordas
    if largura < LARGURA_PADRAO + 4 or altura < ALTURA_PADRAO + 4:
        print(
            f"Aviso: Labirinto demasiado pequeno para o padrão '42' "
            f"(mínimo {LARGURA_PADRAO + 4}x{ALTURA_PADRAO + 4})."
        )
        if largura < LARGURA_PADRAO + 4 or altura < ALTURA_PADRAO + 4:
            print(
                f"Aviso: Labirinto demasiado pequeno para o padrão '42' "
                f"(mínimo {LARGURA_PADRAO + 4}x{ALTURA_PADRAO + 4})."
            )
            return set()  # era: return False

    # 2. Calcular posição de início para centrar o padrão
    x_inicio = (largura - LARGURA_PADRAO) // 2
    y_inicio = (altura - ALTURA_PADRAO) // 2

    # 3. Marcar quais células fazem parte do padrão
    celulas_42: set[tuple[int, int]] = set()
    for py in range(ALTURA_PADRAO):
        for px in range(LARGURA_PADRAO):
            if PADRAO_42[py][px] == 1:
                cx = x_inicio + px
                cy = y_inicio + py
                celulas_42.add((cx, cy))

    # 4. Fechar todas as paredes dessas células (valor 0xF = 1111 em binário)
    for (cx, cy) in celulas_42:
        grelha[cy][cx] = 0xF

    # 5. Corrigir vizinhos para manter coerência das paredes
    # Se uma célula do "42" tem parede num lado, o vizinho também tem de ter
    direcoes = {
        'N': (0, -1, 0b0001, 0b0100),  # bit N na atual, bit S no vizinho
        'E': (1,  0, 0b0010, 0b1000),  # bit E na atual, bit W no vizinho
        'S': (0,  1, 0b0100, 0b0001),  # bit S na atual, bit N no vizinho
        'W': (-1, 0, 0b1000, 0b0010),  # bit W na atual, bit E no vizinho
    }

    for (cx, cy) in celulas_42:
        for _, (dx, dy, _, bit_vizinho) in direcoes.items():
            nx, ny = cx + dx, cy + dy
            # Só corrigir vizinhos que NÃO fazem parte do padrão
            if (
                0 <= nx < largura
                and 0 <= ny < altura
                and (nx, ny) not in celulas_42
            ):
                # Adicionar a parede no lado do vizinho que toca o "42"
                grelha[ny][nx] |= bit_vizinho
    print(f"Padrão '42' aplicado em x={x_inicio}, y={y_inicio}")
    return celulas_42  # devolve o set em vez de True