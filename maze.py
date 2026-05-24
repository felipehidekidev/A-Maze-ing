import random

class Labirinto:
    def __init__(self, largura: int, altura: int):
        self.largura = largura
        self.altura = altura
        self.grelha = [[15 for _ in range(largura)] for _ in range(altura)]
        
        # Precisamos de uma matriz idêntica para saber quem já visitámos (True ou False)
        self.visitado = [[False for _ in range(largura)] for _ in range(altura)]
        
        self.direcoes = {
            'N': (0, -1, 1),
            'E': (1, 0, 2),
            'S': (0, 1, 4),
            'W': (-1, 0, 8)
        }

    def dentro_dos_limites(self, x: int, y: int) -> bool:
        return 0 <= x < self.largura and 0 <= y < self.altura

    def partir_parede(self, x1: int, y1: int, x2: int, y2: int, direcao: str):
        direcoes_opostas = {'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'}
        dir_oposta = direcoes_opostas[direcao]
        
        self.grelha[y1][x1] -= self.direcoes[direcao][2]
        self.grelha[y2][x2] -= self.direcoes[dir_oposta][2]

    # O NOSSO ALGORITMO GERADOR
    def gerar(self, x_inicial: int = 0, y_inicial: int = 0, seed: int | None = None) -> None:
        if seed is not None:
            random.seed(seed)
        # A nossa Stack (Pilha de backtracking). Começa com a primeira célula.
        pilha = [(x_inicial, y_inicial)]
        self.visitado[y_inicial][x_inicial] = True

        while len(pilha) > 0:
            # Pegamos na célula atual (a última da pilha) sem a remover ainda
            cx, cy = pilha[-1]
            
            # 1. Procurar vizinhos válidos e não visitados
            vizinhos_validos = []
            
            for dir_nome, (dx, dy, _) in self.direcoes.items():
                nx, ny = cx + dx, cy + dy  # Coordenadas do vizinho
                
                if self.dentro_dos_limites(nx, ny) and not self.visitado[ny][nx]:
                    vizinhos_validos.append((nx, ny, dir_nome))
            
            # 2. Se houver vizinhos disponíveis, avançamos
            if vizinhos_validos:
                # Escolhe um vizinho aleatório da lista
                nx, ny, direcao = random.choice(vizinhos_validos)
                
                # Derruba as paredes entre a atual e o vizinho escolhido
                self.partir_parede(cx, cy, nx, ny, direcao)
                
                # Marca o vizinho como visitado e mete-o na pilha
                self.visitado[ny][nx] = True
                pilha.append((nx, ny))
            else:
                # Se não houver vizinhos livres, faz BACKTRACK (remove da pilha para recuar)
                pilha.pop()
    def desenhar(self, caminho_solucao=None, celulas_42=None):
        """Desenha o labirinto em ASCII no terminal."""
        altura_desenho = self.altura * 2 + 1
        largura_desenho = self.largura * 2 + 1
        bloco = [["#" for _ in range(largura_desenho)] for _ in range(altura_desenho)]

        for y in range(self.altura):
            for x in range(self.largura):
                cx = x * 2 + 1
                cy = y * 2 + 1
                bloco[cy][cx] = " "
            
                valor_celula = self.grelha[y][x]
                if (valor_celula & 1) == 0: bloco[cy - 1][cx] = " "
                if (valor_celula & 2) == 0: bloco[cy][cx + 1] = " "
                if (valor_celula & 4) == 0: bloco[cy + 1][cx] = " "
                if (valor_celula & 8) == 0: bloco[cy][cx - 1] = " "

        # Pintar células do padrão "42" com caractere especial
        if celulas_42:
            for (x, y) in celulas_42:
                cx = x * 2 + 1
                cy = y * 2 + 1
                bloco[cy][cx] = "█"

        if caminho_solucao:
            for i in range(len(caminho_solucao)):
                x, y = caminho_solucao[i]
                cx = x * 2 + 1
                cy = y * 2 + 1
                bloco[cy][cx] = "."
                if i < len(caminho_solucao) - 1:
                    nx, ny = caminho_solucao[i+1]
                    ncx = cx + (nx - x)
                    ncy = cy + (ny - y)
                    bloco[ncy][ncx] = "."

        for linha in bloco:
            print("".join(linha))
    def resolver(self, x_inicio: int, y_inicio: int, x_fim: int, y_fim: int):
        # A Fila (Queue) para o BFS. Começa com a coordenada inicial.
        fila = [(x_inicio, y_inicio)]
        
        # Guardar as células visitadas pelo solver
        visitados_solver = [[False for _ in range(self.largura)] for _ in range(self.altura)]
        visitados_solver[y_inicio][x_inicio] = True
        
        # Dicionário para reconstruir o caminho mais tarde: { filho: pai }
        pais = {}
        encontrou = False

        while len(fila) > 0:
            cx, cy = fila.pop(0) # Retira o PRIMEIRO (Diferença crucial para o DFS)

            # Se chegámos ao destino, podemos parar a busca
            if cx == x_fim and cy == y_fim:
                encontrou = True
                break

            # Ver vizinhos possíveis de acordo com as paredes abertas
            valor_celula = self.grelha[cy][cx]

            for dir_nome, (dx, dy, bit_parede) in self.direcoes.items():
                nx, ny = cx + dx, cy + dy

                # 1. O vizinho tem de estar no mapa
                if self.dentro_dos_limites(nx, ny) and not visitados_solver[ny][nx]:
                    # 2. A parede entre a célula atual e o vizinho tem de estar ABERTA (bit igual a 0)
                    if (valor_celula & bit_parede) == 0:
                        visitados_solver[ny][nx] = True
                        pais[(nx, ny)] = (cx, cy) # Memoriza que chegámos a (nx, ny) vindos de (cx, cy)
                        fila.append((nx, ny))

        # Reconstruir o caminho se encontrámos a saída
        caminho = []
        if encontrou:
            atual = (x_fim, y_fim)
            while atual != (x_inicio, y_inicio):
                caminho.append(atual)
                atual = pais[atual] # Anda para trás usando o histórico de pais
            caminho.append((x_inicio, y_inicio))
            caminho.reverse() # Inverte para o caminho ir do início ao fim
            
        return caminho