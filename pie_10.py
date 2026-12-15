"""Слайд 10. Из чего складываются просрочки и что с незакрытыми СЗ."""
import matplotlib.pyplot as plt
import seaborn as sns

from main import IMAGES_DIR, due_orders, load_data

df = load_data()
df_due = due_orders(df)

overdue_by_type = df_due[df_due["is_overdue"]]["work_type"].value_counts()
colors = {"Закупка": "#C62828", "Ремонт": "#EF6C00", "Производство": "#156570"}

not_closed = df[~df["is_closed"]]
not_closed_status = {
    "Просрочены": not_closed["is_overdue"].sum(),
    "Срок ещё не наступил": (~not_closed["is_overdue"]).sum(),
}

sns.set_theme(style="white")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.5), dpi=100)

_, labels1, values1 = ax1.pie(
    overdue_by_type, labels=overdue_by_type.index,
    colors=[colors[name] for name in overdue_by_type.index],
    autopct=lambda pct: f"{pct:.0f}%\n({pct * overdue_by_type.sum() / 100:.0f})",
    startangle=90, wedgeprops={"edgecolor": "white", "linewidth": 2},
)
for text in labels1:   # подписи видов работ снаружи, тёмные
    text.set(fontsize=13, color="#37474F")
for text in values1:   # проценты внутри секторов, белые
    text.set(fontsize=13, color="white", fontweight="bold")
ax1.set_title(f"Просроченные СЗ по видам работ (всего {overdue_by_type.sum()})", fontsize=14, fontweight="bold")

_, _, values2 = ax2.pie(not_closed_status.values(), labels=not_closed_status.keys(), colors=["#C62828", "#B0BEC5"],
        autopct=lambda pct: f"{pct * len(not_closed) / 100:.0f}", startangle=90,
        wedgeprops={"edgecolor": "white", "linewidth": 2, "width": 0.45},
        pctdistance=0.78, textprops={"fontsize": 13, "fontweight": "bold"})
values2[0].set_color("white")  # число на красном секторе
ax2.set_title(f"Незакрытые СЗ (всего {len(not_closed)})", fontsize=14, fontweight="bold")

plt.tight_layout()
plt.savefig(IMAGES_DIR / "slide10_pie.jpg", dpi=150)
plt.show()
