import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.spatial import Voronoi, voronoi_plot_2d

df = pd.read_csv("data/partido_prueba.csv")

# Tomar el frame del medio del partido
frame_medio = df["frame"].unique()[len(df["frame"].unique()) // 2]
datos_frame = df[df["frame"] == frame_medio]

aliados = datos_frame[datos_frame["equipo"] == "aliado"][["x", "y"]].values
rivales = datos_frame[datos_frame["equipo"] == "rival"][["x", "y"]].values
balon = datos_frame[datos_frame["equipo"] == "balon"][["x", "y"]].values

# Combinar puntos para Voronoi
puntos = np.vstack([aliados, rivales])
equipos = ["aliado"] * len(aliados) + ["rival"] * len(rivales)

# Agregar puntos espejo en los bordes para que Voronoi cubra toda la cancha
bordes = np.array(
    [
        [-100, -100],
        [740, -100],
        [-100, 580],
        [740, 580],
        [320, -100],
        [320, 580],
        [-100, 240],
        [740, 240],
    ]
)
puntos_ext = np.vstack([puntos, bordes])

vor = Voronoi(puntos_ext)

fig, ax = plt.subplots(figsize=(13, 8))
fig.patch.set_facecolor("#1a1a2e")
ax.set_facecolor("#0f3460")

# Colorear regiones de Voronoi
for idx, region_idx in enumerate(vor.point_region[: len(puntos)]):
    region = vor.regions[region_idx]
    if -1 in region or len(region) == 0:
        continue
    poligono = [vor.vertices[i] for i in region]
    color = "#00d4ff" if equipos[idx] == "aliado" else "#ff4757"
    ax.fill(*zip(*poligono), alpha=0.3, color=color)
    ax.plot(*zip(*poligono, poligono[0]), color=color, linewidth=0.5, alpha=0.5)

# Dibujar campo
ax.axvline(x=320, color="white", linestyle="--", alpha=0.5, linewidth=1.5)
circulo = plt.Circle(
    (320, 240), 60, color="white", fill=False, alpha=0.5, linewidth=1.5
)
ax.add_patch(circulo)
campo = plt.Rectangle(
    (0, 0), 640, 480, linewidth=2, edgecolor="white", facecolor="none"
)
ax.add_patch(campo)

# Dibujar robots
ax.scatter(
    aliados[:, 0],
    aliados[:, 1],
    c="#00d4ff",
    s=200,
    zorder=5,
    edgecolors="white",
    linewidths=1.5,
)
ax.scatter(
    rivales[:, 0],
    rivales[:, 1],
    c="#ff4757",
    s=200,
    zorder=5,
    edgecolors="white",
    linewidths=1.5,
)

# Dibujar balón
if len(balon) > 0:
    ax.scatter(
        balon[:, 0],
        balon[:, 1],
        c="#ffd700",
        s=250,
        zorder=6,
        marker="*",
        edgecolors="white",
        linewidths=1,
    )
    ax.annotate(
        "Balón",
        (balon[0, 0], balon[0, 1]),
        color="#ffd700",
        fontsize=9,
        xytext=(8, 8),
        textcoords="offset points",
    )

# Leyenda
leyenda = [
    mpatches.Patch(color="#00d4ff", alpha=0.5, label="Zona Aliados"),
    mpatches.Patch(color="#ff4757", alpha=0.5, label="Zona Rivales"),
    plt.Line2D(
        [0],
        [0],
        marker="o",
        color="w",
        markerfacecolor="#00d4ff",
        markersize=10,
        label="Robot Aliado",
    ),
    plt.Line2D(
        [0],
        [0],
        marker="o",
        color="w",
        markerfacecolor="#ff4757",
        markersize=10,
        label="Robot Rival",
    ),
    plt.Line2D(
        [0],
        [0],
        marker="*",
        color="w",
        markerfacecolor="#ffd700",
        markersize=12,
        label="Balón",
    ),
]
ax.legend(
    handles=leyenda,
    facecolor="#1a1a2e",
    labelcolor="white",
    fontsize=9,
    loc="upper left",
)

ax.set_xlim(0, 640)
ax.set_ylim(0, 480)
ax.set_title(
    f"Diagrama de Voronoi - Control del Espacio (Frame {frame_medio})",
    color="white",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.tick_params(colors="white")
for spine in ax.spines.values():
    spine.set_edgecolor("white")

plt.tight_layout()
plt.savefig(
    "outputs/voronoi.png", dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor()
)
print("Voronoi guardado en outputs/voronoi.png")
