# A-Maze-ing | 42 Project

Este projeto consiste num ecossistema completo para geração, resolução e visualização de labirintos, desenvolvido em Python. O projeto inclui um gerador autónomo via algoritmo DFS (Depth-First Search) com backtracking, um resolvedor baseado em BFS (Breadth-First Search) e uma interface gráfica interativa em Pygame.

O gerador está preparado para integrar o padrão geométrico "42" no centro do labirinto e suporta a inicialização por sementes aleatórias (seeds).

---

## 🛠️ Estrutura do Projeto

O projeto está dividido de forma modular:
- `src/mazegen/`: Pacote Python distribuível contendo o motor do labirinto (`MazeGenerator`).
- `a_maze_ing.py`: Script principal que orquestra a leitura de configurações e inicializa a GUI.
- `gui.py`: Interface gráfica interativa feita em Pygame.
- `pyproject.toml`: Configuração de empacotamento do pacote `mazegen`.

---

## 🚀 Instalação e Configuração

Para garantir que todas as dependências (como o Pygame) fiquem isoladas, recomenda-se o uso de um ambiente virtual (`venv`).

```bash
# 1. Clonar o repositório e entrar na pasta
cd amazeteste

# 2. Criar e ativar o ambiente virtual (No macOS/Linux)
python3 -m venv venv
source venv/bin/activate

# 3. Instalar o projeto e o pacote local 'mazegen'
python3 -m pip install .

## 💻 Como Utilizar

O projeto pode ser executado de duas formas distintas:

### 1. Comando Autónomo de Terminal (CLI)
Após a instalação com o `pip`, o comando `mazegen` fica registado globalmente no teu ambiente virtual. Podes gerar labirintos diretamente no terminal especificando a largura e a altura:

```bash
mazegen 15 10

### 2. Modo Jogo com Interface Gráfica (Pygame)
Para correr o ecossistema completo com leitura de ficheiro de configuração e exibição gráfica, executa o script principal passando o teu ficheiro de configuração:

```bash
python3 a_maze_ing.py config.txt

## 🧠 O Que Aprendi com Este Projeto

O desenvolvimento deste ecossistema permitiu consolidar conceitos avançados de engenharia de software, algoritmos e arquitetura de sistemas:

* **Algoritmos de Grafos**: Implementação prática de **DFS (Depth-First Search)** com *backtracking* para a geração de caminhos perfeitos e **BFS (Breadth-First Search)** para encontrar o caminho mais curto de forma eficiente.
* **Manipulação de Bitwise**: Uso de máscaras de bits para representar as paredes das células de forma compacta (N=1, E=2, S=4, W=8), otimizando o uso de memória da matriz.
* **Empacotamento e Distribuição em Python**: Estruturação de um projeto profissional utilizando `pyproject.toml` e a diretoria `src/`, permitindo a criação de comandos CLI autónomos via `project.scripts`.
* **Padrões de Arquitetura (Bilingue e Modular)**: Criação de pontes de compatibilidade (*aliases* e *kwargs*) para integrar um pacote nativo em inglês com sistemas legados e interfaces gráficas em português.
* **Desenvolvimento de GUIs Event-Driven**: Modelação de ciclos de renderização e gestão de inputs/eventos em tempo real com a biblioteca **Pygame**.

---

## 📚 Fontes e Recursos Utilizados

Para a execução e refinamento deste projeto, recorreu-se às seguintes fontes e auxílios tecnológicos:

* **Documentação Oficial**:
    * [Python Documentation](https://docs.python.org/) (Tipagem estática com `typing` e gestão de argumentos com `sys.argv`).
    * [Pygame Community Wiki](https://www.pygame.org/wiki/tutorials) (Gestão de loops gráficos e deteção de eventos de teclado).
    * [Setuptools Packaging Guide](https://setuptools.pypa.io/) (Configuração de pacotes locais e mapeamento de caminhos).
* **Assistência de Inteligência Artificial**:
    * Uso estratégico de IA (Gemini) como parceira de *pair programming* para a refatoração da arquitetura do código, resolução de conflitos de escopo de imports e aceleração do processo de *debugging* sob pressão de tempo.

    ## 👥 Divisão de Tarefas (fhideki- & abeleza-)

Para garantir a modularidade do projeto, as responsabilidades foram divididas equitativamente entre os dois membros da equipa:

### 💻 fhideki- (Core & Infraestrutura)
* **Algoritmos Principais**: Implementação do **DFS** (Geração) e **BFS** (Resolução) no motor do labirinto.
* **Lógica de Bitwise**: Criação do sistema de máscaras de bits ($N=1, E=2, S=4, W=8$) para a gestão eficiente das paredes.
* **Empacotamento (CLI)**: Configuração do `pyproject.toml` e estruturação da diretoria `src/` para expor o comando autónomo `mazegen`.

### 🎨 abeleza- (Interface & Integração)
* **Interface Gráfica (`gui.py`)**: Desenvolvimento do loop interativo em **Pygame**, gestão de eventos (Teclas R, P, C, ESC) e renderização gráfica.
* **I/O de Ficheiros**: Criação do `config_parser.py` (leitura de configurações) e `output_writer.py` (gravação do mapa).
* **Geometria da 42**: Implementação do `pattern42.py` para bloquear e aplicar o logo da 42 no centro da matriz.

### 🤝 Integração Conjunta
* **Ponte Bilingue**: Trabalho em equipa para criar *aliases* e suporte a `**kwargs` no construtor do pacote, garantindo a compatibilidade do motor em inglês com a GUI em português.