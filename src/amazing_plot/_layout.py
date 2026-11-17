"""Общие хелперы раскладки осей."""

import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes

AxesResult = Axes | np.ndarray

SUBPLOT_LAYOUT = {
    1: (1, 1),
    2: (2, 1),
    3: (3, 1),
    4: (2, 2),
}


def normalize_axes(ax):
    """Вернуть переданные оси в виде списка."""
    if ax is None:
        return None
    if isinstance(ax, Axes):
        return [ax]
    return list(np.asarray(ax, dtype=object).flat)


def axis_for(axes, index):
    """Выбрать ось для подграфика или сообщить о нехватке осей."""
    if len(axes) == 1:
        return axes[0]
    if index >= len(axes):
        raise ValueError(
            f'Передано {len(axes)} осей, требуется как минимум {index + 1}'
        )
    return axes[index]


def subplot_layout(n):
    """Вернуть (rows, cols) для n подграфиков."""
    if n <= 0:
        raise ValueError('Число подграфиков должно быть положительным')
    if n <= 4:
        return SUBPLOT_LAYOUT[n]

    cols = math.ceil(math.sqrt(n))
    return math.ceil(n / cols), cols


def new_subplot(n, index):
    """Создать n-й (с нуля) подграфик из раскладки для n графиков."""
    rows, cols = subplot_layout(n)
    return plt.subplot(rows, cols, index + 1)


def axes_result(axes):
    """Привести оси к формату matplotlib: Axes или ndarray.

    Одна ось возвращается как Axes, несколько — как одномерный ndarray
    без дублей, в порядке первого появления. Пустой результат — пустой
    ndarray.
    """
    unique = []
    for ax in axes:
        if not any(ax is existing for existing in unique):
            unique.append(ax)

    if not unique:
        return np.empty(0, dtype=object)
    if len(unique) == 1:
        return unique[0]
    return np.asarray(unique, dtype=object)


def visible_axes(axes=None):
    """Вернуть оси без colorbar; по умолчанию — оси текущей фигуры."""
    if axes is None:
        axes = plt.gcf().get_axes()
    else:
        axes = normalize_axes(axes)
    return [ax for ax in axes if not hasattr(ax, '_colorbar')]


def validate_columns(data, *cols):
    """Проверить наличие колонок и выбросить понятный KeyError."""
    missing = set(cols) - set(data.columns)
    if missing:
        raise KeyError(
            f'Следующие колонки отсутствуют в данных: {missing}'
        )
