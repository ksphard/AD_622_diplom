"""Слайд 9. Проверка гипотезы: в закупке доля просрочки выше, чем в производстве.

H0: доли просрочки в закупке и производстве равны.
H1: в закупке доля просрочки выше (односторонний z-тест для разности двух долей).
"""
import math

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

from main import IMAGES_DIR, due_orders, load_data

ALPHA = 0.05
df_due = due_orders(load_data())

purchase = df_due[df_due["work_type"] == "Закупка"]["is_overdue"]
production = df_due[df_due["work_type"] == "Производство"]["is_overdue"]

n_purchase, x_purchase = len(purchase), purchase.sum()
n_production, x_production = len(production), production.sum()
p_purchase = x_purchase / n_purchase
p_production = x_production / n_production

# Общая доля и стандартная ошибка разности долей
p_pool = (x_purchase + x_production) / (n_purchase + n_production)
se = math.sqrt(p_pool * (1 - p_pool) * (1 / n_purchase + 1 / n_production))
z_stat = (p_purchase - p_production) / se

# Функция нормального распределения через функцию ошибок
p_value = 1 - 0.5 * (1 + math.erf(z_stat / math.sqrt(2)))
z_critical = 1.645  # для alpha = 0.05, односторонний тест

print(f"Закупка: {x_purchase} из {n_purchase} ({p_purchase:.1%})")
print(f"Производство: {x_production} из {n_production} ({p_production:.1%})")
print(f"z = {z_stat:.2f}, p-value = {p_value:.4f}")
print("H0 отвергаем" if p_value < ALPHA else "H0 не отвергаем")

# График: стандартное нормальное распределение, критическая область и наше значение z
x = np.linspace(-4, 4, 400)
y = np.exp(-x ** 2 / 2) / math.sqrt(2 * math.pi)

sns.set_theme(style="white")
fig, ax = plt.subplots(figsize=(9, 6), dpi=100)
ax.plot(x, y, color="#156570", linewidth=2)
ax.fill_between(x, y, where=x >= z_critical, color="#C62828", alpha=0.3,
                label=f"Критическая область (α = {ALPHA})")
ax.axvline(z_stat, color="#C62828", linestyle="--", linewidth=2, label=f"Наше значение z = {z_stat:.2f}")
ax.text(-3.8, 0.33, f"z = {z_stat:.2f}\np-value = {p_value:.4f}", fontsize=14, fontweight="bold",
        bbox={"facecolor": "white", "edgecolor": "#C62828", "boxstyle": "round,pad=0.4"})

ax.set_title("Z-тест: закупка против производства", fontsize=15, fontweight="bold")
ax.set_xlabel("z")
ax.set_yticks([])
ax.legend(loc="upper right")
sns.despine(left=True)

plt.tight_layout()
plt.savefig(IMAGES_DIR / "slide9_z_test.jpg", dpi=150)
plt.show()
