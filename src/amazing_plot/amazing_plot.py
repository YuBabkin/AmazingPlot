"""
Модуль для неонового свечения графиков

Автор: Юрий Бабкин
Дата: 2025-11-11 13:43
"""

import matplotlib.pyplot as plt
import numpy as np
from contextlib import contextmanager

GLOW_LAYER_1_ALPHA = 0.10
GLOW_LAYER_2_ALPHA = 0.4
GLOW_LAYER_1_WIDTH_MULTIPLIER = 8
GLOW_LAYER_2_WIDTH_MULTIPLIER = 3
GLOW_SIZE_EXPONENT = 1.5


@contextmanager
def use_amazing_plot():
    """Контекстный менеджер для использования кастомного plot."""
    original_plot = plt.plot
    original_scatter = plt.scatter

    plt.plot = pplot
    plt.scatter = pscatter
    try:
        yield
    finally:
        plt.plot = original_plot
        plt.scatter = original_scatter


class AmazingPatcher:
    """Патчер для замены plt.plot. Использование:
        patcher = AmazingPatcher()
        patcher.apply()
    """

    def __init__(self):
        self.original_plot = plt.plot
        self.original_scatter = plt.scatter

    def apply(self) -> None:
        plt.plot = pplot
        plt.scatter = pscatter

    def restore(self) -> None:
        plt.plot = self.original_plot
        plt.scatter = self.original_scatter


def pplot(*args, ax=None, **kwargs):
    """Тот же plot(), с теми же интерфейсам, но с эффектом неонового свечения.

    Косяки:
        * не использовать аргумент "ms"!!!
    """
    target = plt.gca() if ax is None else ax
    lines = target.plot(*args, **kwargs)
    if not isinstance(lines, list):
        lines = [lines]

    safe_kwargs = {k: v for k, v in kwargs.items() if k != 'label'}

    for line in lines:
        color = line.get_color()
        linestyle = line.get_linestyle()
        linewidth = line.get_linewidth()
        marker = line.get_marker()
        markersize = line.get_markersize()
        xdata, ydata = line.get_data()

        kwargs1 = dict(safe_kwargs)
        kwargs2 = dict(safe_kwargs)

        kwargs1.update(
            linestyle=linestyle,
            linewidth=linewidth + GLOW_LAYER_1_WIDTH_MULTIPLIER,
            color=color,
            alpha=GLOW_LAYER_1_ALPHA,
            marker=marker,
            markersize=markersize + 1.2 * GLOW_LAYER_1_WIDTH_MULTIPLIER,
        )
        kwargs2.update(
            linestyle=linestyle,
            linewidth=linewidth + GLOW_LAYER_2_WIDTH_MULTIPLIER,
            color=color,
            alpha=GLOW_LAYER_2_ALPHA,
            marker=marker,
            markersize=markersize + 1.2 * GLOW_LAYER_2_WIDTH_MULTIPLIER,
        )

        target.plot(xdata, ydata, **kwargs1)
        target.plot(xdata, ydata, **kwargs2)

    return lines[0] if len(lines) == 1 else lines


def pscatter(x, y, ax=None, **kwargs):
    target = plt.gca() if ax is None else ax
    scatter = target.scatter(x, y, **kwargs)

    color = scatter.get_facecolor()[0]
    size = kwargs.get('s')
    if size is None:
        size = 20
    if isinstance(size, (list, tuple)):
        size = np.asarray(size)

    target.scatter(x, y,
                   s=size + GLOW_LAYER_1_WIDTH_MULTIPLIER ** GLOW_SIZE_EXPONENT,
                   color=color, alpha=GLOW_LAYER_1_ALPHA)
    target.scatter(x, y,
                   s=size + GLOW_LAYER_2_WIDTH_MULTIPLIER ** GLOW_SIZE_EXPONENT,
                   color=color, alpha=GLOW_LAYER_2_ALPHA)
    return scatter
