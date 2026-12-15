"""Слайд 5. Воронка выполнения СЗ с наступившим сроком."""
import matplotlib.pyplot as plt
import seaborn as sns

from main import IMAGES_DIR, due_orders, load_data

df_due = due_orders(load_data())

steps = ["Срок наступил", "Есть получение", "Закрыта", "Закрыта в срок"]
counts = [
    len(df_due),
    (df_due["qty_received"] > 0).sum(),
    df_due["is_closed"].sum(),
    (df_due["is_closed"] & ~df_due["is_overdue"]).sum(),
]
colors = ["#90A4AE", "#90A4AE", "#90A4AE", "#2E7D32"]

sns.set_theme(style="white")
fig, ax = plt.subplots(figsize=(9, 6), dpi=100)
bars = ax.barh(steps, counts, color=colors)
ax.invert_yaxis()  # первый этап сверху

for bar, count in zip(bars, counts):
    share = count / counts[0]
    ax.text(bar.get_width() + 8, bar.get_y() + bar.get_height() / 2,
            f"{count} ({share:.0%})", va="center", fontsize=13, fontweight="bold", color="#37474F")

ax.set_title("Воронка выполнения служебных записок", fontsize=15, fontweight="bold")
ax.set_xlabel("Количество СЗ")
ax.set_xlim(0, counts[0] * 1.25)
ax.tick_params(axis="y", labelsize=13)
sns.despine()

plt.tight_layout()
plt.savefig(IMAGES_DIR / "slide5_funnel.jpg", dpi=150)
plt.show()
