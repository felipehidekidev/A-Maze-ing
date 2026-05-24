from dataclasses import dataclass
from typing import Optional


@dataclass
class MazeConfig:
    """Guarda todas as configurações do labirinto."""
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    seed: Optional[int] = None


def parse_config(filepath: str) -> MazeConfig:

    dados: dict[str, str] = {}

    # --- 1. LER O FICHEIRO ---
    try:
        with open(filepath, "r") as f:
            for numero_linha, linha in enumerate(f, start=1):
                linha = linha.strip()

                # Ignorar linhas vazias e comentários
                if not linha or linha.startswith("#"):
                    continue

                # Validar formato KEY=VALUE
                if "=" not in linha:
                    print(f"Erro na linha {numero_linha}: formato inválido '{linha}'")
                    print("Cada linha deve ter o formato: CHAVE=VALOR")
                    raise SystemExit(1)

                chave, _, valor = linha.partition("=")
                dados[chave.strip()] = valor.strip()

    except FileNotFoundError:
        print(f"Erro: Ficheiro '{filepath}' não encontrado.")
        raise SystemExit(1)

    # --- 2. VERIFICAR CHAVES OBRIGATÓRIAS ---
    obrigatorias = ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"]
    for chave in obrigatorias:
        if chave not in dados:
            print(f"Erro: A chave obrigatória '{chave}' está em falta no config.")
            raise SystemExit(1)

    # --- 3. CONVERTER E VALIDAR CADA VALOR ---
    try:
        width = int(dados["WIDTH"])
        height = int(dados["HEIGHT"])
    except ValueError:
        print("Erro: WIDTH e HEIGHT devem ser números inteiros.")
        raise SystemExit(1)

    if width <= 0 or height <= 0:
        print("Erro: WIDTH e HEIGHT devem ser maiores que zero.")
        raise SystemExit(1)

    # Converter ENTRY e EXIT do formato "x,y" para tuplo (x, y)
    try:
        ex, ey = dados["ENTRY"].split(",")
        entry = (int(ex), int(ey))

        xx, xy = dados["EXIT"].split(",")
        exit_ = (int(xx), int(xy))
    except ValueError:
        print("Erro: ENTRY e EXIT devem ter o formato x,y  (ex: 0,0)")
        raise SystemExit(1)

    # Verificar se ENTRY e EXIT estão dentro dos limites
    if not (0 <= entry[0] < width and 0 <= entry[1] < height):
        print(f"Erro: ENTRY {entry} está fora dos limites do labirinto ({width}x{height}).")
        raise SystemExit(1)

    if not (0 <= exit_[0] < width and 0 <= exit_[1] < height):
        print(f"Erro: EXIT {exit_} está fora dos limites do labirinto ({width}x{height}).")
        raise SystemExit(1)

    if entry == exit_:
        print("Erro: ENTRY e EXIT não podem ser a mesma célula.")
        raise SystemExit(1)

    # Converter PERFECT para booleano
    perfect_str = dados["PERFECT"].lower()
    if perfect_str not in ("true", "false"):
        print("Erro: PERFECT deve ser 'True' ou 'False'.")
        raise SystemExit(1)
    perfect = perfect_str == "true"

    # SEED é opcional
    seed: Optional[int] = None
    if "SEED" in dados:
        try:
            seed = int(dados["SEED"])
        except ValueError:
            print("Erro: SEED deve ser um número inteiro.")
            raise SystemExit(1)

    return MazeConfig(
        width=width,
        height=height,
        entry=entry,
        exit=exit_,
        output_file=dados["OUTPUT_FILE"],
        perfect=perfect,
        seed=seed,
    )