"""
Модуль для неонового свечения графиков

Автор: Юрий Бабкин
Дата: 2025-11-11 13:43
"""

import matplotlib.pyplot as plt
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
    line, = target.plot(*args, **kwargs)

    color = line.get_color()
    linestyle = line.get_linestyle()
    linewidth = line.get_linewidth()
    marker = line.get_marker()
    markersize = line.get_markersize()

    safe_kwargs = {k: v for k, v in kwargs.items() if k != 'label'}

    kwargs1 = dict(safe_kwargs)
    kwargs2 = dict(safe_kwargs)

    kwargs1['linestyle'] = linestyle
    kwargs1['linewidth'] = linewidth + GLOW_LAYER_1_WIDTH_MULTIPLIER
    kwargs1['color'] = color
    kwargs1['alpha'] = GLOW_LAYER_1_ALPHA
    kwargs1['marker'] = marker
    kwargs1['markersize'] = markersize + 1.2 * GLOW_LAYER_1_WIDTH_MULTIPLIER

    kwargs2['linestyle'] = linestyle
    kwargs2['linewidth'] = linewidth + GLOW_LAYER_2_WIDTH_MULTIPLIER
    kwargs2['color'] = color
    kwargs2['alpha'] = GLOW_LAYER_2_ALPHA
    kwargs2['marker'] = marker
    kwargs2['markersize'] = markersize + 1.2 * GLOW_LAYER_2_WIDTH_MULTIPLIER

    target.plot(*args, **kwargs1)
    target.plot(*args, **kwargs2)

    return line


def pscatter(x, y, ax=None, **kwargs):
    target = plt.gca() if ax is None else ax
    scatter = target.scatter(x, y, **kwargs)

    color = scatter.get_facecolor()[0]
    size = kwargs.get('s', 20)

    target.scatter(x, y,
                   s=size + GLOW_LAYER_1_WIDTH_MULTIPLIER ** GLOW_SIZE_EXPONENT,
                   color=color, alpha=GLOW_LAYER_1_ALPHA)
    target.scatter(x, y,
                   s=size + GLOW_LAYER_2_WIDTH_MULTIPLIER ** GLOW_SIZE_EXPONENT,
                   color=color, alpha=GLOW_LAYER_2_ALPHA)
    return scatter
