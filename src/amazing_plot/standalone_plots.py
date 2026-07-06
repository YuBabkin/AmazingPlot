"""
Отдельные функции для быстрого построения графиков по данным из DataFrame.

Created on April 17 12:25:00 2025
"""

import numpy as np
import matplotlib.pyplot as plt

SIZE_SUBPLOT = {
    1: (1, 1),
    2: (2, 1),
    3: (3, 1),
    4: (2, 2),
}

DEFAULT_MARKER_SIZE = 8
DEFAULT_MARKER = '+'
DEFAULT_LINESTYLE = 'None'
DEFAULT_ALPHA = 0.5


def plot_df(data, x_col, y_col, **kwargs):
    plt.plot(data[x_col], data[y_col], **kwargs)


def plot_dual(data, x_col, y1_col, y2_col, title='',
              color1="tab:blue", color2="tab:red", show=True, **args):
    """
    Строит график с двумя величинами на разных осях Y.

    Параметры:
        data - DataFrame
        x_col - название колонки для оси X
        y1_col - название колонки для левой оси Y
        y2_col - название колонки для правой оси Y
    """
    if x_col == 'index':
        x_coords = data.index
    else:
        x_coords = data[x_col]

    fig, ax1 = plt.subplots()
    ax2 = ax1.twinx()

    ax1.plot(x_coords, data[y1_col], color=color1, label=y1_col,
             linestyle='', marker='+', **args)
    ax1.set_xlabel(x_col)
    ax1.set_ylabel(y1_col, color=color1, fontsize=12)
    ax1.tick_params(axis="y", labelcolor=color1)
    ax1.grid(True, alpha=0.3)

    ax2.plot(x_coords, data[y2_col], color=color2, label=y2_col,
             linestyle='', marker='+', **args)
    ax2.set_ylabel(y2_col, color=color2, fontsize=12)
    ax2.tick_params(axis="y", labelcolor=color2)

    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()
    if show:
        plt.show()


def plot_with_start_label(data, x_col, y_col,
                          time_format='%Y-%m-%d %H:%M:%S', **kwargs):
    """
    Рисует траекторию с подписью первой точки.

    Args:
        data: DataFrame с данными РЛС
        x_col: столбец X или 'index'
        y_col: столбец Y или 'index'
        time_format: формат времени для подписи
    """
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

    plt.plot(x_coords, y_coords, '+', **kwargs)
    plt.xlabel(x_col)
    plt.ylabel(y_col)

    time_label = data['time'].iloc[0].strftime(time_format)
    plt.text(first_x, first_y, time_label,
             fontsize=9, ha='right', va='top',
             bbox=dict(boxstyle='round,pad=0.3',
                       facecolor='white', edgecolor='white', alpha=0.5),
             zorder=10)


def plot_with_group(data, x_col, y_col, gr_col, **kwargs):
    """Отрисовка с разделением линий по признаку столбца gr_col.

    Args:
        data (dataframe): исходная таблица
        x_col (str):
        y_col (str):
        gr_col (str): столбец, по значениям которого будут группироваться данные
    """
    for gr in sorted(data[gr_col].unique()):
        dt = data[data[gr_col] == gr]
        plt.plot(dt[x_col], dt[y_col], **kwargs)


def multiplot_by_group(data, x_cols, y_col, gr_col, share=True, **kwargs):
    """Отрисовка с разделением на подграфики по признаку столбца gr_col.

    Args:
        data (dataframe): исходная таблица
        x_cols (str/list):
        y_col (str):
        gr_col (str): столбец, по значениям которого будут группироваться данные
        share (bool): синхронизировать масштаб осей
    """
    if not isinstance(x_cols, list):
        x_cols = [x_cols]

    for gr in sorted(data[gr_col].unique()):
        dt = data[data[gr_col] == gr]

        for i, _x in enumerate(x_cols):
            plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i + 1)
            plt.plot(dt[_x], dt[y_col], **kwargs)

    if share:
        fig = plt.gcf()
        axes = fig.get_axes()
        for ax in axes:
            ax.sharey(axes[1])


def decorate_plot(xlabel: str = None,
                  ylabel: str = None,
                  title: str = None,
                  legend: bool = False,
                  file_name: str = None,
                  show: bool = True,
                  grid: bool = False,
                  close: bool = False):
    """
    Оформление графика — подписи осей, заголовка, легенда, сетка,
    возможность сохранить в файл.
    """
    if title:
        plt.title(title)
    if xlabel:
        plt.xlabel(xlabel)
    if ylabel:
        plt.ylabel(ylabel)
    if grid:
        plt.grid()
    if legend:
        plt.legend(loc='best')
    if show:
        plt.tight_layout()
        plt.show()
    if file_name:
        plt.savefig(file_name)
    if close:
        plt.close()


def set_limits(LIM_X, LIM_Y):
    fig = plt.gcf()
    axes = fig.get_axes()
    for i, lim in enumerate(LIM_X):
        axes[i].set_xlim([lim[0], lim[1]])
        axes[i].set_ylim([LIM_Y[0], LIM_Y[1]])
