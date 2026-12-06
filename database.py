import pandas as pd
from sqlalchemy import create_engine, text

_engine = create_engine("postgresql://paulo:paulo2131@localhost:7777/scrap_carros")

# Valores impossíveis/placeholder descartados antes de qualquer análise.
# Não são outliers estatísticos: são erros de coleta (ex.: km = 999999, 9999999, 2147483647; preço = R$ 9).
KM_PLACEHOLDER_MIN = 999_999   # km >= este valor é descartado
PRECO_MINIMO = 1_000           # preço abaixo deste valor é descartado


def carregar_dados() -> pd.DataFrame:
    params = {"km_max": KM_PLACEHOLDER_MIN, "preco_min": PRECO_MINIMO}

    df = pd.read_sql(text("""
        SELECT id, preco, ano, quilometragem, modelo,
               marca, combustivel, cambio,
               cor, tipo_veiculo, direcao
        FROM cars
        WHERE preco IS NOT NULL
          AND marca IS NOT NULL
          AND preco >= :preco_min
          AND (quilometragem IS NULL OR quilometragem < :km_max)
    """), _engine, params=params)

    total = pd.read_sql(text(
        "SELECT count(*) AS n FROM cars WHERE preco IS NOT NULL AND marca IS NOT NULL"
    ), _engine)["n"].iloc[0]
    print(f"Valores absurdos ignorados: {total - len(df):,} registros "
          f"(preço < R$ {PRECO_MINIMO:,} ou km >= {KM_PLACEHOLDER_MIN:,})")

    return df
