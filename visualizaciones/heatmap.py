import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Cargar datos
df = pd.read_csv("data/partido_prueba.csv")

# Separar por equipo
aliados = df[df["equipo"] == "aliado"]
rivales = df[df["equipo"] == "rival"]
balon = df[df["equipo"] == "balon"]

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Mapa de Calor - Copa FutBotMX", fontsize=16, fontweight="bold")

# Heatmap equipo aliado
sns.kdeplot(x=aliados["x"], y=aliados["y"], fill=True, cmap="Blues", ax=axes[0])
axes[0].set_title("Equipo Aliado")
axes[0].set_xlim(0, 640)
axes[0].set_ylim(0, 480)

# Heatmap equipo rival
sns.kdeplot(x=rivales["x"], y=rivales["y"], fill=True, cmap="Reds", ax=axes[1])
axes[1].set_title("Equipo Rival")
axes[1].set_xlim(0, 640)
axes[1].set_ylim(0, 480)

plt.tight_layout()
plt.savefig("outputs/heatmap.png", dpi=150)
plt.show()
print("Heatmap guardado en outputs/heatmap.png")
