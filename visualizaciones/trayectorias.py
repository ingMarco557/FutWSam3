import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("data/partido_prueba.csv")

fig, ax = plt.subplots(figsize=(12, 7))
fig.patch.set_facecolor("#1a1a2e")
ax.set_facecolor("#16213e")

# Dibujar campo de fútbol robótico
campo = plt.Rectangle(
    (0, 0), 640, 480, linewidth=2, edgecolor="white", facecolor="#0f3460", alpha=0.4
)
ax.add_patch(campo)
ax.axvline(x=320, color="white", linestyle="--", alpha=0.4, linewidth=1)
circulo = plt.Circle((320, 240), 60, color="white", fill=False, alpha=0.4, linewidth=1)
ax.add_patch(circulo)

colores = {
    "aliado": {
        "robots": ["robot_aliado_1", "robot_aliado_2"],
        "color": ["#00d4ff", "#0099cc"],
    },
    "rival": {
        "robots": ["robot_rival_1", "robot_rival_2"],
        "color": ["#ff4757", "#cc0000"],
    },
    "balon": {"robots": ["balon"], "color": ["#ffd700"]},
}

for equipo, config in colores.items():
    for robot, color in zip(config["robots"], config["color"]):
        datos = df[df["id"] == robot].sort_values("frame")
        if datos.empty:
            continue
        ax.plot(datos["x"], datos["y"], color=color, linewidth=2, alpha=0.8, zorder=3)
        ax.scatter(
            datos["x"].iloc[0],
            datos["y"].iloc[0],
            color=color,
            s=80,
            marker="o",
            zorder=4,
        )
        ax.scatter(
            datos["x"].iloc[-1],
            datos["y"].iloc[-1],
            color=color,
            s=120,
            marker="*",
            zorder=5,
        )
        ax.annotate(
            robot,
            (datos["x"].iloc[-1], datos["y"].iloc[-1]),
            color=color,
            fontsize=7,
            alpha=0.8,
            xytext=(5, 5),
            textcoords="offset points",
        )

# Leyenda
leyenda = [
    mpatches.Patch(color="#00d4ff", label="Aliados"),
    mpatches.Patch(color="#ff4757", label="Rivales"),
    mpatches.Patch(color="#ffd700", label="Balón"),
]
ax.legend(
    handles=leyenda,
    loc="upper right",
    facecolor="#1a1a2e",
    labelcolor="white",
    fontsize=9,
)

ax.set_xlim(0, 640)
ax.set_ylim(0, 480)
ax.set_title(
    "Trayectorias del Partido - Copa FutBotMX",
    color="white",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
ax.tick_params(colors="white")
for spine in ax.spines.values():
    spine.set_edgecolor("white")

plt.tight_layout()
plt.savefig(
    "outputs/trayectorias.png",
    dpi=150,
    bbox_inches="tight",
    facecolor=fig.get_facecolor(),
)
print("Trayectorias guardadas en outputs/trayectorias.png")
