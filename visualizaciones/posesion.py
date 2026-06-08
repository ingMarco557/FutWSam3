import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("data/partido_prueba.csv")

# Calcular posesión: qué equipo está más cerca del balón en cada frame
frames = df["frame"].unique()
posesion = []

for frame in frames:
    datos_frame = df[df["frame"] == frame]
    balon = datos_frame[datos_frame["id"] == "balon"]
    if balon.empty:
        continue

    bx, by = balon["x"].values[0], balon["y"].values[0]

    robots = datos_frame[datos_frame["equipo"].isin(["aliado", "rival"])]
    distancias = []
    for _, robot in robots.iterrows():
        dist = np.sqrt((robot["x"] - bx) ** 2 + (robot["y"] - by) ** 2)
        distancias.append(
            {"id": robot["id"], "equipo": robot["equipo"], "distancia": dist}
        )

    if distancias:
        mas_cerca = min(distancias, key=lambda x: x["distancia"])
        posesion.append(
            {
                "frame": frame,
                "timestamp": datos_frame["timestamp"].values[0],
                "equipo": mas_cerca["equipo"],
            }
        )

df_posesion = pd.DataFrame(posesion)

# Contar frames por equipo
conteo = df_posesion["equipo"].value_counts()
total = len(df_posesion)
pct_aliado = conteo.get("aliado", 0) / total * 100
pct_rival = conteo.get("rival", 0) / total * 100

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
fig.patch.set_facecolor("#1a1a2e")

# --- Gráfica 1: Barra de posesión total ---
ax1.set_facecolor("#16213e")
ax1.barh(["Posesión"], [pct_aliado], color="#00d4ff", label=f"Aliado {pct_aliado:.1f}%")
ax1.barh(
    ["Posesión"],
    [pct_rival],
    color="#ff4757",
    label=f"Rival {pct_rival:.1f}%",
    left=[pct_aliado],
)
ax1.set_xlim(0, 100)
ax1.set_title(
    "Posesión del Balón - Copa FutBotMX", color="white", fontsize=14, fontweight="bold"
)
ax1.tick_params(colors="white")
ax1.set_xlabel("Porcentaje (%)", color="white")
for spine in ax1.spines.values():
    spine.set_edgecolor("white")

# Etiquetas dentro de la barra
ax1.text(
    pct_aliado / 2,
    0,
    f"{pct_aliado:.1f}%",
    ha="center",
    va="center",
    color="white",
    fontweight="bold",
    fontsize=13,
)
ax1.text(
    pct_aliado + pct_rival / 2,
    0,
    f"{pct_rival:.1f}%",
    ha="center",
    va="center",
    color="white",
    fontweight="bold",
    fontsize=13,
)

leyenda = [
    mpatches.Patch(color="#00d4ff", label=f"Aliado {pct_aliado:.1f}%"),
    mpatches.Patch(color="#ff4757", label=f"Rival {pct_rival:.1f}%"),
]
ax1.legend(handles=leyenda, facecolor="#1a1a2e", labelcolor="white", loc="lower right")

# --- Gráfica 2: Línea de tiempo de posesión ---
ax2.set_facecolor("#16213e")
colores_tiempo = [
    "#00d4ff" if e == "aliado" else "#ff4757" for e in df_posesion["equipo"]
]
ax2.bar(
    df_posesion["timestamp"],
    [1] * len(df_posesion),
    color=colores_tiempo,
    width=0.04,
    alpha=0.8,
)
ax2.set_title(
    "Línea de Tiempo de Posesión", color="white", fontsize=12, fontweight="bold"
)
ax2.set_xlabel("Tiempo (segundos)", color="white")
ax2.set_yticks([])
ax2.tick_params(colors="white")
for spine in ax2.spines.values():
    spine.set_edgecolor("white")

plt.tight_layout()
plt.savefig(
    "outputs/posesion.png", dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor()
)
print("Posesión guardada en outputs/posesion.png")
