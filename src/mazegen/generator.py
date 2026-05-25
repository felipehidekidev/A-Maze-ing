# src/mazegen/generator.py

import random
from typing import Optional


class MazeGenerator:
    """
    Gerador de labirintos usando DFS com backtracking.

    Example:
        >>> gen = MazeGenerator(width=10, height=10, seed=42)
        >>> gen.generate()
        >>> path = gen.solve(0, 0, 9, 9)
        >>> print(len(path))
    """

    DIRECTIONS: dict[str, tuple[int, int, int]] = {
        'N': (0, -1, 1),
        'E': (1,  0, 2),
        'S': (0,  1, 4),
        'W': (-1, 0, 8),
    }

    OPPOSITE: dict[str, str] = {
        'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'
    }

    def __init__(
        self,
        width: int,
        height: int,
        seed: Optional[int] = None,
    ) -> None:
        """
        Inicializa o gerador de labirintos.
        """
        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be greater than zero.")

        self.width = width
        self.height = height
        self.seed = seed
        self.grid: list[list[int]] = [
            [15 for _ in range(width)] for _ in range(height)
        ]
        self._visited: list[list[bool]] = [
            [False for _ in range(width)] for _ in range(height)
        ]
        
        # --- ATALHOS PARA COMPATIBILIDADE EM PORTUGUÊS ---
        self.largura = width
        self.altura = height
        self.grelha = self.grid

    def _in_bounds(self, x: int, y: int) -> bool:
        """Verifica se as coordenadas estão dentro dos limites."""
        return 0 <= x < self.width and 0 <= y < self.height

    def _remove_wall(
        self, x1: int, y1: int, x2: int, y2: int, direction: str
    ) -> None:
        """Remove a parede entre duas células adjacentes."""
        bit = self.DIRECTIONS[direction][2]
        opp_bit = self.DIRECTIONS[self.OPPOSITE[direction]][2]
        self.grid[y1][x1] -= bit
        self.grid[y2][x2] -= opp_bit

    def generate(
        self,
        start_x: int = 0,
        start_y: int = 0,
        blocked: Optional[set[tuple[int, int]]] = None,
    ) -> None:
        """Gera o labirinto usando DFS com backtracking."""
        if self.seed is not None:
            random.seed(self.seed)

        blocked = blocked or set()

        for (bx, by) in blocked:
            if self._in_bounds(bx, by):
                self._visited[by][bx] = True

        stack = [(start_x, start_y)]
        self._visited[start_y][start_x] = True

        while stack:
            cx, cy = stack[-1]
            neighbors = []

            for dir_name, (dx, dy, _) in self.DIRECTIONS.items():
                nx, ny = cx + dx, cy + dy
                if self._in_bounds(nx, ny) and not self._visited[ny][nx]:
                    neighbors.append((nx, ny, dir_name))

            if neighbors:
                nx, ny, direction = random.choice(neighbors)
                self._remove_wall(cx, cy, nx, ny, direction)
                self._visited[ny][nx] = True
                stack.append((nx, ny))
            else:
                stack.pop()

    def solve(
        self,
        start_x: int,
        start_y: int,
        end_x: int,
        end_y: int,
    ) -> list[tuple[int, int]]:
        """Resolve o labirinto usando BFS."""
        queue = [(start_x, start_y)]
        visited: list[list[bool]] = [
            [False for _ in range(self.width)] for _ in range(self.height)
        ]
        visited[start_y][start_x] = True
        parents: dict[tuple[int, int], tuple[int, int]] = {}
        found = False

        while queue:
            cx, cy = queue.pop(0)
            if cx == end_x and cy == end_y:
                found = True
                break

            cell_val = self.grid[cy][cx]
            for _, (dx, dy, bit) in self.DIRECTIONS.items():
                nx, ny = cx + dx, cy + dy
                if (
                    self._in_bounds(nx, ny)
                    and not visited[ny][nx]
                    and (cell_val & bit) == 0
                ):
                    visited[ny][nx] = True
                    parents[(nx, ny)] = (cx, cy)
                    queue.append((nx, ny))

        if not found:
            return []

        path = []
        current: tuple[int, int] = (end_x, end_y)
        while current != (start_x, start_y):
            path.append(current)
            current = parents[current]
        path.append((start_x, start_y))
        path.reverse()
        return path

    # --- MÉTODOS DE ATALHO EM PORTUGUÊS PARA O A_MAZE_ING.PY ---
    def gerar(self, x_inicial=0, y_inicial=0, seed=None, celulas_bloqueadas=None) -> None:
        if seed is not None:
            self.seed = seed
        self.generate(start_x=x_inicial, start_y=y_inicial, blocked=celulas_bloqueadas)

    def resolver(self, x_inicio: int, y_inicio: int, x_fim: int, y_fim: int) -> list[tuple[int, int]]:
        return self.solve(start_x=x_inicio, start_y=y_inicio, end_x=x_fim, end_y=y_fim)


# --- ADICIONAR A CLASSE LABIRINTO COMO UM "ALIAS" (APELIDO) ---
# Desta forma, se alguém fizer 'from mazegen.generator import Labirinto', funciona!
Labirinto = MazeGenerator


# --- A FUNÇÃO MAIN QUE O COMANDO DE TERMINAL MAZEGEN IRÁ EXECUTAR ---
def main() -> None:
    """Ponto de entrada para o comando de terminal 'mazegen'."""
    import sys
    from pattern42 import calcular_celulas_42, aplicar_42

    if len(sys.argv) < 3:
        print("Uso: mazegen <largura> <altura>")
        sys.exit(1)

    try:
        w = int(sys.argv[1])
        h = int(sys.argv[2])
    except ValueError:
        print("Erro: Dimensões devem ser números inteiros.")
        sys.exit(1)

    # Executa o modo de terminal puro usando a tua estrutura em inglês
    gen = MazeGenerator(width=w, height=h)
    celulas_42 = calcular_celulas_42(w, h)
    gen.generate(start_x=0, start_y=0, blocked=celulas_42)
    aplicar_42(gen.grid, w, h)
    caminho = gen.solve(start_x=0, start_y=0, end_x=w-1, end_y=h-1)

    print(f"\n--- LABIRINTO {w}x{h} GERADO COM SUCESSO VIA TERMINAL ---")
    print(f"Caminho resolvido contém {len(caminho)} passos.")

if __name__ == "__main__":
    main()