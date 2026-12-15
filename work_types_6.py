"""Слайд 6. Доля просроченных СЗ по видам работ."""
import matplotlib.pyplot as plt
import seaborn as sns

from main import IMAGES_DIR, due_orders, load_data

df_due = due_orders(load_data())

share = (
    df_due.groupby("work_type")["is_overdue"].mean()
    .sort_values(ascending=False)
    * 100
)
colors = {"Закупка": "#C62828", "Ремонт": "#EF6C00", "Производство": "#156570"}

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(9, 6), dpi=100)
ax.bar(share.index, share.values, color=[colors[name] for name in share.index], width=0.6)

# Подписываем процент над каждым столбцом
for p in ax.patches:
    if p.get_height() > 0:
        ax.text(p.get_x() + p.get_width() / 2, p.get_height() + 0.8,
                f"{p.get_height():.1f}%", ha="center", fontsize=14, fontweight="bold")

ax.axhline(df_due["is_overdue"].mean() * 100, color="#37474F", linestyle="--", linewidth=1.2)
ax.text(2.33, df_due["is_overdue"].mean() * 100 + 0.8, "в среднем 32,3%", ha="right", color="#37474F")

ax.set_title("Доля просроченных СЗ по видам работ", fontsize=15, fontweight="bold")
ax.set_ylabel("Доля просрочки, %")
ax.set_ylim(0, share.max() * 1.2)
ax.tick_params(axis="x", labelsize=13)

plt.tight_layout()
plt.savefig(IMAGES_DIR / "slide6_work_types.jpg", dpi=150)
plt.show()
