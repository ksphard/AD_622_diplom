"""Слайд 4. KPI-карточки: сколько СЗ и сколько из них просрочено."""
import matplotlib.pyplot as plt
import seaborn as sns

from main import IMAGES_DIR, due_orders, load_data

df = load_data()
df_due = due_orders(df)
overdue = df_due["is_overdue"].sum()

kpis = [
    {"title": "ВСЕГО СЛУЖЕБНЫХ ЗАПИСОК\n(2025–2026 годы)", "value": f"{len(df)}",
     "color": "#156570", "bg": "#E3F2FD"},
    {"title": "СРОК ВЫПОЛНЕНИЯ НАСТУПИЛ\n(на 13.12.2026)", "value": f"{len(df_due)}",
     "color": "#2E7D32", "bg": "#E8F5E9"},
    {"title": "ПРОСРОЧЕНО\n(позже плана или не выполнено)", "value": f"{overdue} ({overdue / len(df_due):.1%})".replace(".", ","),
     "color": "#C62828", "bg": "#FFEBEE"},
]

sns.set_theme(style="white")
fig, axes = plt.subplots(1, 3, figsize=(14, 3.5), dpi=100)
fig.patch.set_facecolor("#F8F9FA")

for i, kpi in enumerate(kpis):
    ax = axes[i]
    ax.set_facecolor(kpi["bg"])
    for spine in ax.spines.values():
        spine.set_color(kpi["color"])
        spine.set_linewidth(1.5)
    ax.text(0.5, 0.75, kpi["title"], ha="center", va="center",
            fontsize=11, fontweight="bold", color="#37474F")
    ax.text(0.5, 0.35, kpi["value"], ha="center", va="center",
            fontsize=26, fontweight="bold", color=kpi["color"])
    ax.set_xticks([])
    ax.set_yticks([])

plt.tight_layout()
plt.savefig(IMAGES_DIR / "slide4_kpi.jpg", dpi=150)
plt.show()
