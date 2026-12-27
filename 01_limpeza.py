from pathlib import Path
import pandas as pd

ENTRADA = Path("dados_brutos.csv")
SAIDA = Path("dados_limpos.csv")


def ler_csv_inmet(caminho: Path) -> pd.DataFrame:
    for codificacao in ("latin1", "cp1252", "utf-8"):
        try:
            df = pd.read_csv(
                caminho,
                sep=";",
                skiprows=8,
                encoding=codificacao,
                decimal=",",
                na_values=["-9999", "-9999.0", "", "NULL"],
            )
            if len(df.columns) > 2:
                return df
        except Exception:
            continue
    raise ValueError("Nao foi possivel ler o CSV. Confere separador, cabecalho ou codificacao.")


def limpar_tabela(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = [col.strip() for col in df.columns]

    col_data = next((c for c in df.columns if "DATA" in c.upper()), None)
    col_hora = next((c for c in df.columns if "HORA" in c.upper()), None)
    col_vento = next((c for c in df.columns if "VELOCIDADE" in c.upper()), None)
    col_dir = next((c for c in df.columns if "DIRE" in c.upper()), None)

    if not col_data or not col_vento:
        raise KeyError(f"Colunas nao encontradas. Disponiveis: {list(df.columns)}")

    hora = (
        df[col_hora].astype(str).str.replace(" UTC", "", regex=False).str.strip()
        if col_hora
        else "00:00"
    )

    dt = pd.to_datetime(df[col_data].astype(str).str.strip() + " " + hora, errors="coerce")

    limpo = pd.DataFrame({
        "datetime": dt,
        "vento_vel_ms": pd.to_numeric(df[col_vento], errors="coerce"),
    })

    if col_dir:
        limpo["vento_dir_deg"] = pd.to_numeric(df[col_dir], errors="coerce")

    limpo = limpo.dropna(subset=["datetime"]).sort_values("datetime")
    limpo.loc[(limpo["vento_vel_ms"] < 0) | (limpo["vento_vel_ms"] > 80), "vento_vel_ms"] = pd.NA

    if "vento_dir_deg" in limpo:
        limpo.loc[(limpo["vento_dir_deg"] < 0) | (limpo["vento_dir_deg"] > 360), "vento_dir_deg"] = pd.NA

    return limpo.drop_duplicates(subset=["datetime"]).reset_index(drop=True)


def main() -> None:
    bruto = ler_csv_inmet(ENTRADA)
    limpo = limpar_tabela(bruto)
    limpo.to_csv(SAIDA, index=False)

    print("Salvo em:", SAIDA)
    print("Total de linhas:", len(limpo))
    print("Valores validos de vento:", int(limpo["vento_vel_ms"].notna().sum()))


if __name__ == "__main__":
    main()
