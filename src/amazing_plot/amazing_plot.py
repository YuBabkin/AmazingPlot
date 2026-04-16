"""
[translate: Модуль для установки стилей отрисовки графиков]

[translate: Автор:] Юрий Бабкин

[translate: Дата:] 2025-11-11 13:43

[translate: Описание:]
"""

import matplotlib.pyplot as plt
from contextlib import contextmanager

import numpy as np
import matplotlib.pyplot as plt
from cycler import cycler

#TODO разные константы для маркеров и линий!

# Константы для эффекта свечения
GLOW_LAYER_1_ALPHA = 0.10
GLOW_LAYER_2_ALPHA = 0.4
GLOW_LAYER_1_WIDTH_MULTIPLIER = 7
GLOW_LAYER_2_WIDTH_MULTIPLIER = 2

FIG_SIZE = (20, 14)

# Включение amazing отрисовки.
# Использование:
# with use_amazing_plot():
#     # Весь код здесь будет использовать ваш plot
#     plt.plot([1, 2, 3], [1, 4, 9])
#     plt.show()
@contextmanager
def use_amazing_plot(doit=True):
    """Контекстный менеджер для использования кастомного plot."""
    original_plot = plt.plot
    original_scatter = plt.scatter

    if doit:
        plt.plot = pplot
        plt.scatter = pscatter

    try:
        yield
    finally:
        # Восстанавливаем оригинал
        plt.plot = original_plot
        plt.scatter = original_scatter

class AmazingPatcher:
    """Патчер для замены plt.plot. Использование:
            patcher = AmazingPatcher()
            patcher.apply()   """
    def __init__(self):
        self.original_plot = plt.plot
        self.original_scatter = plt.scatter

    def apply(self):
        plt.plot = pplot
        plt.scatter = pscatter

    def restore(self):
        plt.plot = self.original_plot
        plt.scatter = self.original_scatter


def pplot(*args, **kwargs):
    """ Тот же plot(), с теми же интерфейсам, но рисуемые графики
        подсвечиваются как на неоновой вывеске в баре.

    Косяки:
        * не использовать аргумент "ms"!!!
    """
    ax = plt.gca()
    line, = ax.plot(*args, **kwargs)

    color      = line.get_color()
    linestyle  = line.get_linestyle()
    linewidth  = line.get_linewidth()
    marker     = line.get_marker()
    markersize = line.get_markersize()

    kwargs.pop('label', None)

    # Сформировать копии kwargs для двух слоев свечения
    kwargs1 = dict(kwargs)
    kwargs2 = dict(kwargs)

    # Настройка свечения для линии
    kwargs1['linestyle'] = linestyle
    kwargs1['linewidth'] = linewidth + GLOW_LAYER_1_WIDTH_MULTIPLIER
    kwargs1['color'] = color
    kwargs1['alpha'] = GLOW_LAYER_1_ALPHA
    kwargs1['marker'] = marker
    # kwargs1['markersize'] = markersize + 1.2*GLOW_LAYER_1_WIDTH_MULTIPLIER
    kwargs1['markersize'] = markersize + 1.2*GLOW_LAYER_1_WIDTH_MULTIPLIER

    kwargs2['linestyle'] = linestyle
    kwargs2['linewidth'] = linewidth + GLOW_LAYER_2_WIDTH_MULTIPLIER
    kwargs2['color'] = color
    kwargs2['alpha'] = GLOW_LAYER_2_ALPHA
    kwargs2['marker'] = marker
    # kwargs2['markersize'] = markersize + 1.2*GLOW_LAYER_2_WIDTH_MULTIPLIER
    kwargs2['markersize'] = markersize + 1.2*GLOW_LAYER_2_WIDTH_MULTIPLIER

    ax.plot(*args, **kwargs1)
    ax.plot(*args, **kwargs2)

    return line


def pscatter(x, y, **kwargs):
    ax = plt.gca()
    # Создаем оригинальные точки
    scatter = ax.scatter(x, y, **kwargs)

    color = scatter.get_facecolor()[0]
    size = kwargs.get('s', 20)

    # Первый слой свечения
    ax.scatter(x, y, s=(size + GLOW_LAYER_1_WIDTH_MULTIPLIER**1.5), color=color, alpha=GLOW_LAYER_1_ALPHA)
    # Второй слой свечения
    ax.scatter(x, y, s=(size + GLOW_LAYER_2_WIDTH_MULTIPLIER**1.5), color=color, alpha=GLOW_LAYER_2_ALPHA)
    return scatter

