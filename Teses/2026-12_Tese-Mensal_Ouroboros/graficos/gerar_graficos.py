"""
Gera os gráficos da tese "O ouroboros da IA e a fuga pela bolsa brasileira".

Como usar (na pasta da tese):
    pip install pandas matplotlib
    python graficos/gerar_graficos.py

Lê os CSVs da pasta dados/ e salva os PNGs na pasta graficos/.
Legacy Research · dez/2026
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager

PASTA = Path(__file__).resolve().parent
DADOS = PASTA.parent / "dados"

# Identidade visual da Legacy: um azul de destaque e cinzas de contexto
AZUL = "#2456D6"
CINZA = "#B9C2CF"
TINTA = "#0B0D10"
TEXTO = "#4A5361"
GRADE = "#E3E7EC"

fonte = "Inter" if any("Inter" in f.name for f in font_manager.fontManager.ttflist) else "DejaVu Sans"
plt.rcParams.update({
    "font.family": fonte,
    "font.size": 12,
    "axes.edgecolor": GRADE,
    "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO,
    "ytick.color": TEXTO,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "figure.facecolor": "white",
})


def br(numero, casas=0):
    """Formata número no padrão brasileiro (vírgula decimal)."""
    texto = f"{numero:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def titulo(fig, principal, subtitulo):
    fig.text(0.06, 0.94, principal, fontsize=17, fontweight="bold", color=TINTA, ha="left")
    fig.text(0.06, 0.885, subtitulo, fontsize=12, color=TEXTO, ha="left")


def rodape(fig, fonte_dados):
    fig.text(0.06, 0.03, f"Fonte: {fonte_dados}. Elaboração: Legacy Research.", fontsize=9.5, color=TEXTO, ha="left")


def salvar(fig, nome):
    caminho = PASTA / nome
    fig.savefig(caminho, dpi=200)
    plt.close(fig)
    print("salvo:", caminho.name)


# 1. Capex dos hyperscalers ---------------------------------------------------
def grafico_capex():
    df = pd.read_csv(DADOS / "capex_hyperscalers.csv")
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.06, right=0.97)
    cores = [AZUL if ano == "2026E" else CINZA for ano in df["ano"]]
    barras = ax.bar(df["ano"], df["capex_bilhoes_usd"], color=cores, width=0.6)
    for barra, valor in zip(barras, df["capex_bilhoes_usd"]):
        ax.text(barra.get_x() + barra.get_width() / 2, valor + 12, f"US$ {br(valor)} bi",
                ha="center", fontsize=12, fontweight="bold", color=TINTA)
    ax.set_yticks([])
    ax.tick_params(axis="x", length=0, labelsize=12)
    ax.set_ylim(0, df["capex_bilhoes_usd"].max() * 1.15)
    titulo(fig, "O que a cobra come: o gasto quase triplicou em dois anos",
           "Capex de Amazon, Alphabet, Meta e Microsoft, em bilhões de dólares (2026 = estimativa)")
    rodape(fig, "Kinea, carta de dez/2026, com dados FactSet")
    salvar(fig, "1_capex_hyperscalers.png")


# 2. Capex em % do caixa operacional ------------------------------------------
def grafico_capex_caixa():
    df = pd.read_csv(DADOS / "capex_vs_caixa_3T26.csv").sort_values("capex_sobre_caixa_operacional_pct")
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.17, right=0.95)
    valores = df["capex_sobre_caixa_operacional_pct"]
    cores = [AZUL if v > 100 else CINZA for v in valores]
    ax.barh(df["empresa"], valores, color=cores, height=0.55)
    for i, v in enumerate(valores):
        ax.text(v + 3, i, f"{br(v)}%", va="center", fontsize=12, fontweight="bold", color=TINTA)
    ax.axvline(100, color=TINTA, linewidth=1.5, linestyle=(0, (4, 4)))
    ax.set_ylim(-1.1, len(df) - 0.5)
    ax.text(101.5, -0.95, "100% = investe tudo que a operação gera", fontsize=10, color=TINTA, va="bottom")
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=12)
    ax.set_xlim(0, valores.max() * 1.18)
    titulo(fig, "Três big techs já gastam mais do que geram de caixa",
           "Capex em % do caixa operacional no 3º trimestre de 2026")
    rodape(fig, "Kinea, carta de dez/2026, com dados FactSet")
    salvar(fig, "2_capex_vs_caixa.png")


# 3. Novembro: Ibovespa x Nasdaq ----------------------------------------------
def grafico_novembro():
    df = pd.read_csv(DADOS / "novembro_2026.csv")
    df["nome"] = df["indicador"].replace({"Nasdaq Composite": "Nasdaq"})
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.06, right=0.97)
    cores = [AZUL if n == "Ibovespa" else CINZA for n in df["nome"]]
    barras = ax.bar(df["nome"], df["variacao_pct"], color=cores, width=0.5)
    ax.axhline(0, color=TINTA, linewidth=1)
    for barra, v in zip(barras, df["variacao_pct"]):
        y = v + 0.35 if v >= 0 else v - 0.35
        ax.text(barra.get_x() + barra.get_width() / 2, y, f"{'+' if v > 0 else ''}{br(v, 2)}%",
                ha="center", va="bottom" if v >= 0 else "top", fontsize=14, fontweight="bold", color=TINTA)
    ax.set_yticks([])
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="x", length=0, labelsize=13)
    ax.set_ylim(df["variacao_pct"].min() * 1.6, df["variacao_pct"].max() * 1.35)
    titulo(fig, "Em novembro, a B3 andou para o lado oposto da IA",
           "Variação em novembro de 2026, em %")
    rodape(fig, "B3 (Bora Investir) e SBT News")
    salvar(fig, "3_novembro_ibov_nasdaq.png")


# 4. A fuga desde o marco zero (só gera quando houver checkpoints) -------------
def grafico_fuga():
    df = pd.read_csv(DADOS / "checkpoints.csv")
    if len(df) < 2:
        print("aguardando checkpoints: gráfico da fuga ainda não gerado")
        return
    base_ibov = df["ibovespa_em_dolar"].iloc[0]
    base_nasdaq = df["nasdaq"].iloc[0]
    df["Ibovespa em US$"] = df["ibovespa_em_dolar"] / base_ibov * 100
    df["Nasdaq"] = df["nasdaq"] / base_nasdaq * 100
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.subplots_adjust(top=0.80, bottom=0.14, left=0.08, right=0.80)
    ax.axhline(100, color=GRADE, linewidth=1)
    for serie, cor in [("Nasdaq", CINZA), ("Ibovespa em US$", AZUL)]:
        ax.plot(df["etapa"], df[serie], color=cor, linewidth=2.5, marker="o", markersize=7)
        ax.text(len(df) - 1 + 0.08, df[serie].iloc[-1], f"{serie}\n{br(df[serie].iloc[-1], 1)}",
                va="center", fontsize=11, fontweight="bold", color=TINTA)
    ax.tick_params(axis="both", length=0)
    ax.grid(axis="y", color=GRADE, linewidth=0.8)
    titulo(fig, "A fuga deu certo?", "Desempenho desde o marco zero, em dólar (marco zero = 100)")
    rodape(fig, "B3, Banco Central e Nasdaq")
    salvar(fig, "4_fuga_desde_marco_zero.png")


if __name__ == "__main__":
    grafico_capex()
    grafico_capex_caixa()
    grafico_novembro()
    grafico_fuga()
