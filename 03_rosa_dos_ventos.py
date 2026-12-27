from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ENTRADA = Path("dados_limpos.csv")
SAIDA = Path("rosa_dos_ventos.png")

SETORES = 16
ANGULOS_BORDA = np.linspace(0, 2 * np.pi, SETORES + 1)
LARGURA_BARRA = (2 * np.pi / SETORES) * 0.92

FAIXAS_VEL = [
    (0.0, 2.0, "0–2 m/s", "#90cdf4"),
    (2.0, 4.0, "2–4 m/s", "#3182ce"),
    (4.0, 6.0, "4–6 m/s", "#2c7a7b"),
    (6.0, 8.0, "6–8 m/s", "#d69e2e"),
    (8.0, 999.0, ">= 8 m/s", "#c53030"),
]


def main() -> None:
    df = pd.read_csv(ENTRADA, parse_dates=["datetime"])
    df = df.dropna(subset=["vento_vel_ms", "vento_dir_deg"]).copy()

    # Garante direcao em [0, 360) e converte azimute meteorologico para radianos no eixo polar
    dir_deg = df["vento_dir_deg"] % 360.0
    setor_idx = ((dir_deg + (180.0 / SETORES)) % 360.0) // (360.0 / SETORES)
    setor_idx = setor_idx.astype(int) % SETORES

    total = len(df)
    if total == 0:
        raise ValueError("Sem registos validos de velocidade e direcao.")

    fig, ax = plt.subplots(figsize=(7.5, 7.5), subplot_kw={"projection": "polar"})
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)

    base_pct = np.zeros(SETORES)
    for vmin, vmax, rotulo, cor in FAIXAS_VEL:
        mascara = (df["vento_vel_ms"] >= vmin) & (df["vento_vel_ms"] < vmax)
        contagens = np.bincount(setor_idx[mascara], minlength=SETORES)
        pct = (contagens / total) * 100.0

        ax.bar(
            ANGULOS_BORDA[:-1],
            pct,
            width=LARGURA_BARRA,
            bottom=base_pct,
            align="edge",
            color=cor,
            edgecolor="white",
            linewidth=0.5,
            label=rotulo,
        )
        base_pct += pct

    rotulos_cardeais = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    ax.set_xticks(np.linspace(0, 2 * np.pi, 8, endpoint=False))
    ax.set_xticklabels(rotulos_cardeais)
    ax.set_ylabel("Frequencia (%)", labelpad=24)
    ax.set_title("Rosa dos Ventos — Estacao A622 (2025)", pad=22)
    ax.legend(title="Velocidade", loc="upper right", bbox_to_anchor=(1.28, 1.12))

    fig.tight_layout()
    fig.savefig(SAIDA, dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Resumo rapido da direcao predominante
    pred_idx = int(np.argmax(base_pct))
    azimute_pred = pred_idx * (360.0 / SETORES)
    print(f"Rosa dos ventos salva em: {SAIDA}")
    print(f"Setor predominante: ~{azimute_pred:.0f}° ({base_pct[pred_idx]:.1f}% das horas validas)")


if __name__ == "__main__":
    main()
