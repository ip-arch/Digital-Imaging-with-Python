import matplotlib.pyplot as plt
import numpy as np

# キャンバスサイズ (幅, 高さ)
w, h = 600, 600
yy, xx = np.mgrid[:h, :w]

# 3つの円の中心と半径（正三角形配置）
r = 165
cx, cy = w / 2, h / 2 + 25
offset = 95

centers = {
    "R": (cx, cy - offset),
    "G": (cx - offset * np.cos(np.pi / 6), cy + offset * np.sin(np.pi / 6)),
    "B": (cx + offset * np.cos(np.pi / 6), cy + offset * np.sin(np.pi / 6)),
}

# 各色のマスクを作成し、RGB各チャンネルに直接割り当て（加法混色）
rgb = np.zeros((h, w, 3), dtype=float)
for i, key in enumerate(["R", "G", "B"]):
    x, y = centers[key]
    rgb[:, :, i] = ((xx - x) ** 2 + (yy - y) ** 2 <= r ** 2).astype(float)

fig, ax = plt.subplots(figsize=(6, 6), facecolor="black")
ax.imshow(rgb)
ax.set_title("Additive Color Chart (RGB)", color="white", fontsize=14, pad=12)
ax.axis("off")

# 外側のラベル配置
ax.text(centers["R"][0], centers["R"][1] - r - 15, "Red", color="white", ha="center", va="bottom", fontsize=12, fontweight="bold")
ax.text(centers["G"][0] - r * 0.6, centers["G"][1] + r * 0.85, "Green", color="white", ha="center", va="top", fontsize=12, fontweight="bold")
ax.text(centers["B"][0] + r * 0.6, centers["B"][1] + r * 0.85, "Blue", color="white", ha="center", va="top", fontsize=12, fontweight="bold")

plt.tight_layout()
plt.savefig("rgb_chart.png", dpi=150, facecolor="black")
plt.show()
