"""
Генератор синтетических данных для примеров VisualiserBigData.

Запуск: python3 -m example.generate_data

Создаёт файл data/example_data.csv со структурой, подходящей
для демонстрации всех видов графиков библиотеки.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / 'data'
OUTPUT_FILE = DATA_DIR / 'example_data.csv'
N = 500
SEED = 42


def generate() -> pd.DataFrame:
    np.random.seed(SEED)

    t = np.linspace(0, 10, N)

    # Базовые сигналы — тренды + шум
    r_trend         = 5 + 2 * np.sin(t * 0.8)
    epsilon_trend   = 1.2 + 0.4 * np.cos(t * 0.5)
    theta_trend     = -0.2 + 0.6 * np.sin(t * 1.1 + 0.5)
    r1_trend        = 1.5 + 0.8 * np.sin(t * 0.3 + 1.2)

    r       = r_trend       + 0.3 * np.random.randn(N)
    epsilon = epsilon_trend + 0.05 * np.random.randn(N)
    theta   = theta_trend   + 0.08 * np.random.randn(N)
    r1      = r1_trend      + 0.1 * np.random.randn(N)


    # Ошибки измерений (производные + шум)
    dR = np.gradient(r) + 0.05 * np.random.randn(N)
    dEpsilon = np.gradient(epsilon) + 0.01 * np.random.randn(N)
    dTheta = np.gradient(theta) + 0.02 * np.random.randn(N)
    dR1 = np.gradient(r1) + 0.03 * np.random.randn(N)

    # Категориальный признак
    np.random.seed(SEED + 1)
    groups = ['alfa', 'beta', 'gamma']
    gr_col = np.random.choice(groups, N)

    # Непрерывный признак для раскраски
    quality = np.clip(
        4 + 2 * np.sin(t * 0.4) + np.random.randn(N) * 0.5,
        0, 10
    )

    # Временные метки
    time_base = pd.Timestamp('2026-06-01 00:00:00')
    timestamps = [time_base + pd.Timedelta(seconds=int(s * 3.6))
                  for s in t]

    # Идентификатор цели — для группировки
    target_id = np.random.choice(['T-100', 'T-200', 'T-300'], N)

    df = pd.DataFrame({
        'timestamp': timestamps,
        'r': np.round(r, 4),
        'epsilon': np.round(epsilon, 4),
        'theta': np.round(theta, 4),
        'r1': np.round(r1, 4),
        'r_trend': np.round(r_trend, 4),
        'epsilon_trend': np.round(epsilon_trend, 4),
        'theta_trend': np.round(theta_trend, 4),
        'r1_trend': np.round(r1_trend, 4),
        'dR': np.round(dR, 6),
        'dEpsilon': np.round(dEpsilon, 6),
        'dTheta': np.round(dTheta, 6),
        'dR1': np.round(dR1, 6),
        'group': gr_col,
        'quality': np.round(quality, 3),
        'target': target_id,
    })

    return df


if __name__ == '__main__':
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df = generate()
    df.to_csv(OUTPUT_FILE, sep=';', index=False)
    print(df)
    print(f'Сгенерировано {len(df)} строк → {OUTPUT_FILE}')
    print(f'Колонки: {", ".join(df.columns)}')
    print(f'Группы:  {df["group"].unique().tolist()}')
    print(f'Цели:    {df["target"].unique().tolist()}')
