#!/usr/bin/env python3
"""
G1 (grafico firma) - Conectividad aerea europea directa: Cancun vs Lima vs Guatemala.
Fuente conteo Cancun: SEDETUR con datos de ASUR y SEDENA (Caribe Mexicano, dic-2025).
Lima y Guatemala: por aeropuerto, fuente secundaria (flightsfrom/prensa).
Datos hv del scoping PULSE_turismo_cultural_scoping.md (seccion 3.2).
Titulo = H1 final confirmado: "El puente con Europa ya esta tendido".
Paleta Pulse: cian #36C6D3 (dato) sobre navy #0A1628. Cero em dashes.
Render en tres tamanos: PNG 800px, PNG 1600px, SVG.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import os

# --- Paleta Pulse ---
NAVY   = "#0A1628"   # fondo / ink
CIAN   = "#36C6D3"   # dato (Cancun, hero)
STEEL  = "#6E8290"   # rivales (muted)
PAPER  = "#F5F3EE"   # texto principal
MUTED  = "#9AA7B2"   # texto secundario / fuente
SAND   = "#E0AE4E"   # acento fino

# --- Datos (hv, scoping 3.2) ---
data = [
    ("Cancún", 15, CIAN),
    ("Lima", 4, STEEL),
    ("Guatemala", 1, STEEL),
]

OUT = os.path.join(os.path.dirname(__file__), "..", "output")
os.makedirs(OUT, exist_ok=True)


def rounded_bar(ax, x0, y, width, height, color, r=0.09):
    """Barra horizontal con extremo redondeado (data-end), anclada a la baseline x0."""
    bb = FancyBboxPatch(
        (x0, y - height / 2.0), width, height,
        boxstyle=f"round,pad=0,rounding_size={r}",
        mutation_aspect=1.0,
        linewidth=0, facecolor=color, clip_on=False, zorder=3,
    )
    ax.add_patch(bb)


def build(figw, figh, base_fs):
    fig = plt.figure(figsize=(figw, figh), dpi=100)
    fig.patch.set_facecolor(NAVY)
    ax = fig.add_axes([0.03, 0.10, 0.94, 0.66])
    ax.set_facecolor(NAVY)

    labels = [d[0] for d in data]
    values = [d[1] for d in data]
    colors = [d[2] for d in data]
    ys = list(range(len(data)))[::-1]  # Cancun arriba

    maxv = 15.0
    for (lab, val, col), y in zip(data, ys):
        rounded_bar(ax, 0, y, val, 0.46, col)
        # valor grande al final de la barra
        ax.text(val + 0.28, y, str(val), va="center", ha="left",
                color=(CIAN if lab == "Cancún" else PAPER),
                fontsize=base_fs * 1.9, fontweight="bold", zorder=4)
        # nombre de ciudad sobre la barra
        ax.text(0.12, y + 0.40, lab, va="bottom", ha="left",
                color=PAPER, fontsize=base_fs * 1.02, fontweight="bold", zorder=4)

    ax.set_xlim(0, maxv + 1.7)
    ax.set_ylim(-0.7, len(data) - 0.15)
    ax.axis("off")

    # baseline sutil
    ax.axvline(0, color=MUTED, lw=1.0, alpha=0.35, zorder=1)

    # Titulo (H1 final confirmado)
    fig.text(0.03, 0.94, "El puente con Europa ya está tendido",
             color=PAPER, fontsize=base_fs * 1.7, fontweight="bold", ha="left")
    fig.text(0.03, 0.885, "Ciudades europeas con vuelo directo: Cancún tiene casi cuatro veces las de Lima",
             color=MUTED, fontsize=base_fs * 0.92, ha="left")
    fig.text(0.97, 0.92, "Riviera Maya Economic Pulse",
             color=MUTED, fontsize=base_fs * 0.72, ha="right")

    # Nota unico Europa Central, debajo de la barra Cancun (acento fino, sin cortarse)
    ax.text(0.2, ys[0] - 0.33,
            "único con enlace directo desde Europa Central (charters polacos)",
            va="center", ha="left", color=SAND, fontsize=base_fs * 0.74,
            fontstyle="italic", zorder=4)

    # Fuente
    fig.text(0.03, 0.055,
             "Cancún: Caribe Mexicano, diciembre 2025, SEDETUR con datos de ASUR y SEDENA.",
             color=MUTED, fontsize=base_fs * 0.66, ha="left")
    fig.text(0.03, 0.022,
             "Lima y Guatemala: conteo por aeropuerto, fuente secundaria. Unidades no idénticas.",
             color=MUTED, fontsize=base_fs * 0.66, ha="left")
    return fig


def main():
    # PNG 800 px de ancho (8 in x 100 dpi)
    fig = build(8.0, 5.0, base_fs=13)
    fig.savefig(os.path.join(OUT, "G1_conectividad_800.png"),
                dpi=100, facecolor=NAVY)
    plt.close(fig)

    # PNG 1600 px de ancho (8 in x 200 dpi)
    fig = build(8.0, 5.0, base_fs=13)
    fig.savefig(os.path.join(OUT, "G1_conectividad_1600.png"),
                dpi=200, facecolor=NAVY)
    plt.close(fig)

    # SVG (vectorial)
    fig = build(8.0, 5.0, base_fs=13)
    fig.savefig(os.path.join(OUT, "G1_conectividad.svg"),
                facecolor=NAVY)
    plt.close(fig)

    # OG 1200x630 (12 in x 6.3 in a 100 dpi), JPEG para Open Graph
    fig = build(12.0, 6.3, base_fs=15)
    fig.savefig(os.path.join(OUT, "pulse-og-europa.jpg"),
                dpi=100, facecolor=NAVY, pil_kwargs={"quality": 88})
    plt.close(fig)

    print("G1 escrito en", os.path.abspath(OUT))
    for f in ["G1_conectividad_800.png", "G1_conectividad_1600.png",
              "G1_conectividad.svg", "pulse-og-europa.jpg"]:
        p = os.path.join(OUT, f)
        print(f"  {f}: {os.path.getsize(p)} bytes")


if __name__ == "__main__":
    main()
