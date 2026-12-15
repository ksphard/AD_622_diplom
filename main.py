"""Подготовка данных: загрузка, очистка и основные метрики."""

from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).parent
DATA_DIR = PROJECT_DIR / "data"
IMAGES_DIR = PROJECT_DIR / "images"
REPORT_DATE = pd.Timestamp("2026-12-13")  # отчётная дата фиксирована, чтобы цифры не менялись


def load_data():
    """Читает три таблицы, приводит даты к datetime и объединяет их в одну."""
    df_orders = pd.read_csv(DATA_DIR / "orders.csv", sep=";")
    df_parts = pd.read_csv(DATA_DIR / "parts.csv", sep=";")
    df_executors = pd.read_csv(DATA_DIR / "executors.csv", sep=";")

    # В CSV даты приходят текстом
    for column in ["date_created", "date_planned", "date_completed"]:
        df_orders[column] = pd.to_datetime(df_orders[column])

    df = df_orders.merge(df_parts, on="part_id", how="left")
    df = df.merge(df_executors.drop(columns="work_type"), on="executor_id", how="left")

    df["is_closed"] = df["date_completed"].notna()           # СЗ закрыта
    df["is_due"] = df["date_planned"] < REPORT_DATE          # плановый срок уже наступил
    df["delay_days"] = (df["date_completed"] - df["date_planned"]).dt.days
    df["is_overdue"] = (df["delay_days"] > 0) | (~df["is_closed"] & df["is_due"])
    return df


def due_orders(df):
    """СЗ с наступившим сроком: только по ним считаем долю просрочки."""
    return df[df["is_due"]].copy()


if __name__ == "__main__":
    df = load_data()
    df_due = due_orders(df)

    print(f"Всего СЗ: {len(df)}")
    print(f"Полных дубликатов: {df.duplicated().sum()}")
    print(f"Пропуски в дате выполнения (незакрытые СЗ): {df['date_completed'].isna().sum()}")
    print(f"Частичная выдача (получено меньше, чем требовалось): "
          f"{((df['qty_received'] > 0) & ~df['is_closed']).sum()}")
    print()
    print(f"СЗ с наступившим сроком: {len(df_due)}")
    print(f"Просрочено: {df_due['is_overdue'].sum()} ({df_due['is_overdue'].mean():.1%})")
    late = df.loc[df["delay_days"] > 0, "delay_days"]
    print(f"Задержка: средняя {late.mean():.1f} дн., медиана {late.median():.0f} дн.")
    not_closed = df[~df["is_closed"]]
    print(f"Не закрыто: {len(not_closed)}, из них просрочено: {not_closed['is_overdue'].sum()}")
    print()
    print(df_due.groupby("work_type")["is_overdue"].agg(["count", "sum", "mean"]))
