from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
OUTPUT_DIR = BASE_DIR / "outputs"
PROCESSED_DIR = OUTPUT_DIR / "processed"
FIGURES_DIR = OUTPUT_DIR / "figures"

DEFAULT_INPUT_CANDIDATES = [RAW_DIR / "dados_clientes.csv"]
DEFAULT_OUTPUT_FILE = PROCESSED_DIR / "dados_clientes_tratado.csv"