from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

ENTRADA = Path("dados_limpos.csv")
GRAF_MENSAL = Path("vento_mensal.png")
GRAF_HIST = Path("vento_histograma.png")
LIMIAR_EOLICO = 4.0  # m/s (referencia inicial simples)


def main() -> None:
    df = pd.read_csv(ENTRADA, parse_dates=["datetime"])
    df = df.dropna(subset=["vento_vel_ms"]).copy()
    df["mes"] = df["datetime"].dt.month

    # 1. Resumo mensal
    resumo = df.groupby("mes")["vento_vel_ms"].agg(
        media="mean",
        maxima="max",
        horas_validas="count",
    )
    acima_limiar = (
        df.assign(acima=df["vento_vel_ms"] >= LIMIAR_EOLICO)
        .groupby("mes")["acima"]
        .mean()
        * 100
    )
    resumo["pct_acima_4ms"] = acima_limiar

    print("=== RESUMO MENSAL (VENTO m/s) ===")
    print(resumo.round(2).to_string())
    print(f"\nMedia geral: {df['vento_vel_ms'].mean():.2f} m/s")
    print(f"Maximo geral: {df['vento_vel_ms'].max():.2f} m/s")
    print(f"% do ano >= {LIMIAR_EOLICO} m/s: {(df['vento_vel_ms'] >= LIMIAR_EOLICO).mean() * 100:.1f}%")

    # 2. Grafico de barras: media mensal
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(resumo.index, resumo["media"], color="#2b6cb0")
    ax.axhline(LIMIAR_EOLICO, color="#c53030", linestyle="--", linewidth=1.2, label=f"Limiar {LIMIAR_EOLICO} m/s")
    ax.set_xticks(range(1, 13))
    ax.set_xlabel("Mes (2025)")
    ax.set_ylabel("Velocidade media (m/s)")
    ax.set_title("Velocidade media mensal do vento")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(GRAF_MENSAL, dpi=150)
    plt.close(fig)

    # 3. Histograma de frequencia
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.hist(df["vento_vel_ms"], bins=25, color="#2c7a7b", edgecolor="white")
    ax.axvline(LIMIAR_EOLICO, color="#c53030", linestyle="--", linewidth=1.2, label=f"Limiar {LIMIAR_EOLICO} m/s")
    ax.set_xlabel("Velocidade do vento (m/s)")
    ax.set_ylabel("Numero de registros (horas)")
    ax.set_title("Distribuicao da velocidade do vento")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(GRAF_HIST, dpi=150)
    plt.close(fig)

    print(f"\nGraficos salvos: {GRAF_MENSAL}, {GRAF_HIST}")


if __name__ == "__main__":
    main()
