"""
Отдельные функции для быстрого построения графиков по данным из DataFrame.

Created on April 17 12:25:00 2025
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import List, Union

from ._layout import (
    SUBPLOT_LAYOUT,
    AxesResult,
    axis_for,
    axes_result,
    new_subplot,
    normalize_axes as _normalize_axes,
    validate_columns,
    visible_axes,
)

# Устаревший публичный алиас, оставлен для совместимости.
SIZE_SUBPLOT = SUBPLOT_LAYOUT

DEFAULT_STYLE = {
    'marker': '+',
    'markersize': 8,
    'linestyle': 'None',
    'alpha': 0.5,
}


def _apply_default_style(kwargs):
    """Дозаполнить параметры стиля значениями по умолчанию."""
    for key, value in DEFAULT_STYLE.items():
        kwargs.setdefault(key, value)
    return kwargs


def plot_df(data, x_col, y_col, ax=None, **kwargs) -> AxesResult:
    """Построить график по двум колонкам и вернуть ось."""
    validate_columns(data, x_col, y_col)
    target = plt.gca() if ax is None else ax
    _apply_default_style(kwargs)
    target.plot(data[x_col], data[y_col], **kwargs)
    return target


def plot_dual(data, x_col, y1_col, y2_col, title='',
              color1="tab:blue", color2="tab:red", show=True,
              ax=None, **args) -> AxesResult:
    """
    Строит график с двумя величинами на разных осях Y.

    Параметры:
        data - DataFrame
        x_col - название колонки для оси X
        y1_col - название колонки для левой оси Y
        y2_col - название колонки для правой оси Y

    Возвращает:
        numpy.ndarray: [левая ось Y, правая ось Y].
    """
    required = [y1_col, y2_col]
    if x_col != 'index':
        required.append(x_col)
    validate_columns(data, *required)

    if x_col == 'index':
        x_coords = data.index
    else:
        x_coords = data[x_col]

    if ax is None:
        fig, ax1 = plt.subplots()
    else:
        ax1 = ax
        fig = ax1.figure
    ax2 = ax1.twinx()

    _apply_default_style(args)

    ax1.plot(x_coords, data[y1_col], color=color1, label=y1_col, **args)
    ax1.set_xlabel(x_col)
    ax1.set_ylabel(y1_col, color=color1, fontsize=12)
    ax1.tick_params(axis="y", labelcolor=color1)
    ax1.grid(True, alpha=0.3)

    ax2.plot(x_coords, data[y2_col], color=color2, label=y2_col, **args)
    ax2.set_ylabel(y2_col, color=color2, fontsize=12)
    ax2.tick_params(axis="y", labelcolor=color2)

    ax1.set_title(title)
    ax1.tick_params(axis='x', labelrotation=45)
    fig.tight_layout()
    if show:
        plt.show()

    return axes_result([ax1, ax2])


def plot_with_start_label(data, x_col, y_col,
                          time_format='%Y-%m-%d %H:%M:%S', ax=None,
                          **kwargs) -> AxesResult:
    """
    Рисует траекторию с подписью первой точки.

    Args:
        data: DataFrame с данными РЛС
        x_col: столбец X или 'index'
        y_col: столбец Y или 'index'
        time_format: формат времени для подписи

    Returns:
        Axes: ось с построенным графиком.
    """
    required = ['time']
    if x_col != 'index':
        required.append(x_col)
    if y_col != 'index':
        required.append(y_col)
    validate_columns(data, *required)

    if x_col == 'index':
        x_coords = data.index
        first_x = x_coords[0]
    else:
        x_coords = data[x_col]
        first_x = x_coords.iloc[0]

    if y_col == 'index':
        y_coords = data.index
        first_y = y_coords[0]
    else:
        y_coords = data[y_col]
        first_y = data[y_col].iloc[0]

    target = plt.gca() if ax is None else ax
    _apply_default_style(kwargs)
    target.plot(x_coords, y_coords, **kwargs)
    target.set_xlabel(x_col)
    target.set_ylabel(y_col)

    time_label = data['time'].iloc[0].strftime(time_format)
    target.text(first_x, first_y, time_label,
                fontsize=9, ha='right', va='top',
                bbox=dict(boxstyle='round,pad=0.3',
                          facecolor='white', edgecolor='white', alpha=0.5),
                zorder=10)
    return target


def plot_with_group(data, x_col, y_col, gr_col, ax=None,
                    **kwargs) -> AxesResult:
    """Отрисовка с разделением линий по признаку столбца gr_col.

    Args:
        data (dataframe): исходная таблица
        x_col (str):
        y_col (str):
        gr_col (str): столбец, по значениям которого будут группироваться данные

    Returns:
        Axes: ось с построенными графиками.
    """
    validate_columns(data, x_col, y_col, gr_col)
    kwargs.pop('label', None)
    target = plt.gca() if ax is None else ax
    _apply_default_style(kwargs)
    for gr in sorted(data[gr_col].unique()):
        dt = data[data[gr_col] == gr]
        target.plot(dt[x_col], dt[y_col], label=gr, **kwargs)
    return target


def multiplot_by_group(data, x_cols, y_col, gr_col, share=True, ax=None,
                       **kwargs) -> AxesResult:
    """Отрисовка с разделением на подграфики по признаку столбца gr_col.

    Args:
        data (dataframe): исходная таблица
        x_cols (str/list):
        y_col (str):
        gr_col (str): столбец, по значениям которого будут группироваться данные
        share (bool): синхронизировать масштаб осей

    Returns:
        Axes | numpy.ndarray: одна ось или массив осей — как у plt.subplots.
    """
    if not isinstance(x_cols, list):
        x_cols = [x_cols]

    validate_columns(data, *x_cols, y_col, gr_col)
    kwargs.pop('label', None)
    axes = _normalize_axes(ax)
    result_axes = []
    _apply_default_style(kwargs)
    for gr in sorted(data[gr_col].unique()):
        dt = data[data[gr_col] == gr]

        for i, _x in enumerate(x_cols):
            if axes is None:
                target = new_subplot(len(x_cols), i)
            else:
                target = axis_for(axes, i)
            result_axes.append(target)
            target.plot(dt[_x], dt[y_col], label=gr, **kwargs)

    if share:
        share_axes = axes
        if share_axes is None:
            share_axes = visible_axes()
        if len(share_axes) > 1:
            for target in share_axes[1:]:
                target.sharey(share_axes[0])

    return axes_result(result_axes)


def decorate_plot(xlabel: str = None,
                  ylabel: str = None,
                  title: str = None,
                  legend: bool = False,
                  file_name: str = None,
                  show: bool = True,
                  grid: bool = False,
                  close: bool = False,
                  ax=None) -> AxesResult:
    """
    Оформление графика — подписи осей, заголовка, легенда, сетка,
    возможность сохранить в файл.

    Returns:
        Axes | numpy.ndarray: оформленные оси; colorbar не входит.
    """
    axes = _normalize_axes(ax)
    if axes is None:
        axes = [plt.gca()]
    for target in axes:
        if title:
            target.set_title(title)
        if xlabel:
            target.set_xlabel(xlabel)
        if ylabel:
            target.set_ylabel(ylabel)
        if legend:
            target.legend(loc='best')

    # Сетку строим на ВСЕХ графиках окна (кроме colorbar)
    if grid:
        for figure in {target.figure for target in axes}:
            for target in figure.get_axes():
                if not hasattr(target, '_colorbar'):
                    target.grid(True)

    for figure in {target.figure for target in axes}:
        figure.tight_layout()
    if file_name:
        axes[0].figure.savefig(file_name)
    if show:
        plt.show()
    if close:
        for figure in {target.figure for target in axes}:
            plt.close(figure)

    return axes_result(visible_axes(axes))


def _normalize_limits(limits: Union[List[float], List[List[float]]],
                      n_axes: int, axis_name: str) -> List[List[float]]:
    """Привести границы осей к списку из n_axes пар [min, max].

    Принимает как одну пару границ, общую для всех осей, так и список
    пар — по одной на каждую ось.

    Args:
        limits: пара границ [min, max] или список таких пар.
        n_axes: число осей (подграфиков), для которых задаются пределы.
        axis_name: имя параметра ('LIM_X' или 'LIM_Y') для текста ошибки.

    Returns:
        Список из n_axes пар границ.

    Raises:
        ValueError: если limits не является парой чисел и не содержит
            ровно n_axes пар.
    """
    values = np.asarray(limits, dtype=float)
    if values.ndim == 1 and values.shape == (2,):
        return [values.tolist()] * n_axes
    if values.ndim == 2 and values.shape[1] == 2:
        if len(values) == 1:
            return [values[0].tolist()] * n_axes
        if len(values) == n_axes:
            return values.tolist()

    raise ValueError(
        f'{axis_name} должен быть парой чисел или содержать по паре '
        f'границ на каждую из {n_axes} осей')


def set_limits(
        LIM_X: Union[List[float], List[List[float]]] = None,
        LIM_Y: Union[List[float], List[List[float]]] = None,
        ax=None) -> AxesResult:
    """Установить пределы X и/или Y для текущих подграфиков.

    Одиночная пара границ применяется ко всем осям. Список пар задаёт
    отдельные пределы для каждой оси и должен иметь длину числа подграфиков.

    Returns:
        Axes | numpy.ndarray: оси, к которым применены пределы.
    """
    axes = _normalize_axes(ax)
    if axes is None:
        axes = visible_axes()
    if not axes or (LIM_X is None and LIM_Y is None):
        return axes_result(axes)

    x_limits = (_normalize_limits(LIM_X, len(axes), 'LIM_X')
                if LIM_X is not None else None)
    y_limits = (_normalize_limits(LIM_Y, len(axes), 'LIM_Y')
                if LIM_Y is not None else None)

    for i, ax in enumerate(axes):
        if x_limits is not None:
            ax.set_xlim(x_limits[i])
        if y_limits is not None:
            ax.set_ylim(y_limits[i])

    return axes_result(axes)
