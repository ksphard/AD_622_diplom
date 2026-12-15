"""Слайд 8. Доля просрочки по исполнителям."""
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Patch

from main import IMAGES_DIR, due_orders, load_data

df_due = due_orders(load_data())

executors = (
    df_due.groupby(["executor_name", "work_type"])["is_overdue"].mean()
    .reset_index()
    .sort_values("is_overdue")
)
colors = {"Закупка": "#C62828", "Ремонт": "#EF6C00", "Производство": "#156570"}

sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(9, 6), dpi=100)
ax.barh(executors["executor_name"], executors["is_overdue"] * 100,
        color=executors["work_type"].map(colors))

for p in ax.patches:
    ax.text(p.get_width() + 0.8, p.get_y() + p.get_height() / 2,
            f"{p.get_width():.0f}%", va="center", fontsize=11)

ax.legend(handles=[Patch(color=c, label=name) for name, c in colors.items()],
          title="Вид работ", loc="lower right")
ax.set_title("Доля просроченных СЗ по исполнителям", fontsize=15, fontweight="bold")
ax.set_xlabel("Доля просрочки, %")
ax.set_xlim(0, 70)

plt.tight_layout()
plt.savefig(IMAGES_DIR / "slide8_executors.jpg", dpi=150)
plt.show()
