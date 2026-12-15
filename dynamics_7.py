"""Слайд 7. Динамика по кварталам: количество СЗ и доля просрочки на двух осях."""
import matplotlib.pyplot as plt
import seaborn as sns

from main import IMAGES_DIR, due_orders, load_data

df_due = due_orders(load_data())

quarters = df_due.groupby(df_due["date_planned"].dt.to_period("Q")).agg(
    orders=("order_id", "count"), overdue_share=("is_overdue", "mean")
)
labels = [f"{q.quarter} кв.\n{q.year}" for q in quarters.index]

sns.set_theme(style="white")
fig, ax1 = plt.subplots(figsize=(13, 5.5), dpi=100)

# Левая ось: столбцы с количеством СЗ
ax1.bar(labels, quarters["orders"], color="#B0BEC5", width=0.6)
ax1.set_ylabel("СЗ с плановым сроком в квартале", color="#546E7A")
ax1.set_ylim(0, quarters["orders"].max() * 1.3)

# Правая ось: линия с долей просрочки поверх столбцов
ax2 = ax1.twinx()
ax2.plot(labels, quarters["overdue_share"] * 100, color="#C62828", marker="o", linewidth=2.5)
ax2.set_ylabel("Доля просрочки, %", color="#C62828")
ax2.set_ylim(0, 60)

for x, value in zip(labels, quarters["overdue_share"] * 100):
    ax2.text(x, value + 3, f"{value:.0f}%", ha="center", fontsize=12, fontweight="bold", color="#C62828",
             bbox={"facecolor": "white", "edgecolor": "#C62828", "boxstyle": "round,pad=0.25"})

ax1.tick_params(axis="x", labelsize=12)
ax1.set_title("Количество СЗ и доля просрочки по кварталам (по плановой дате)", fontsize=15, fontweight="bold")
plt.tight_layout()
plt.savefig(IMAGES_DIR / "slide7_dynamics.jpg", dpi=150)
plt.show()
