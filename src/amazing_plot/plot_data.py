"""
Created on April 17 12:25:00 2025

Набор функций для удобного построения графиков по данным из DataFrame
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from typing import Union, List, Optional
import itertools

SIZE_SUBPLOT = {
    1: (1, 1),
    2: (2, 1),
    3: (3, 1),
    4: (2, 2)
    }

DEFAULT_MARKER_SIZE = 8
DEFAULT_MARKER = '+'
DEFAULT_LINESTYLE = 'None'
DEFAULT_ALPHA = 0.5

def plot_df(data, x_col, y_col, **kwargs):
    plt.plot(data[x_col], data[y_col], **kwargs)


def plot_dual(data, x_col, y1_col, y2_col, title='', color1="tab:blue", color2="tab:red", show=True, **args):
    """
    Строит график с двумя величинами на разных осях Y.

    Параметры:
    df - DataFrame
    x_cols - название колоноки для оси X
    y1_col - название колонки для левой оси Y
    y2_col - название колонки для правой оси Y
    args - общие аргументы для функции plot()

    Пример использования:
    plot_dual_y(df_stats, ['timestamp'], 'mean', 'count')
    """

    # Подготовка координат
    if x_col == 'index':
        x_coords = data.index
    else:
        x_coords = data[x_col]

    fig, ax1 = plt.subplots()
    ax2 = ax1.twinx()  # создаем вторую ось Y

    # Левая ось Y - первая величина
    ax1.plot(x_coords, data[y1_col], color=color1, label=y1_col, linestyle='', marker='+', **args)
    ax1.set_xlabel(x_col[0])
    ax1.set_ylabel(y1_col, color=color1, fontsize=12)
    ax1.tick_params(axis="y", labelcolor=color1)
    ax1.grid(True, alpha=0.3)

    # Правая ось Y - вторая величина
    ax2 = ax1.twinx()
    ax2.plot(x_coords, data[y2_col], color=color2, label=y2_col, linestyle='', marker='+', **args)
    ax2.set_ylabel(y2_col, color=color2, fontsize=12)
    ax2.tick_params(axis="y", labelcolor=color2)

    # Общая подпись и поворот меток
    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()
    if show:
        plt.show()

def plot_with_start_label(data, x_col, y_col, time_format='%Y-%m-%d %H:%M:%S', **kwargs):
    """
    Рисует траекторию с подписью первой точки.

    Args:
        data: DataFrame с данными РЛС
        x_col: столбец X или 'index'
        y_col: столбец Y или 'index'
        time_format: формат времени для подписи
    """
    # Подготовка координат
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

    # Подпись первой точки
    time_label = data['time'].iloc[0].strftime(time_format)
    plt.text(first_x, first_y, time_label,
             fontsize=9, ha='right', va='top',
             bbox=dict(boxstyle='round,pad=0.3',
                      facecolor='white', edgecolor='white', alpha=0.5),
             zorder=10)


def plot_with_group(data, x_col, y_col, gr_col, **kwargs):
    """ отрисовка отделяя линиями по признаку столбца gr_col

    Args:
        data (dataframe): -- исходняя таблица
        x_col (str):
        y_col (str):
        gr_col (str): -- стобец, по значениям которого будут группироваться данные
    """

    for gr in data['gr_col'].unique():
        dt = data[data[gr_col] == gr]

        plt.plot(dt[x_col], dt[y_col], **kwargs)

def multiplot_by_group(data, x_cols, y_col, gr_col, share=True, **kwargs):
    """ отрисовка отделяя линиями по признаку столбца gr_col

    Args:
        data (dataframe): -- исходняя таблица
        x_cols (str/list):
        y_cols (str):
        gr_col (str): -- стобец, по значениям которого будут группироваться данные
        share (bool):
    """
        # входящие аргументы должны быть/стать списками
    if not isinstance(x_cols, list):
        x_cols = [x_cols]

    for gr in data['gr_col'].unique():
        dt = data[data[gr_col] == gr]

        for i, _x in enumerate(x_cols):
            plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i+1)
            plt.plot(dt[_x], dt[y_col], **kwargs)

    # сделать масштаб одинаковым по всем графикам
    if share:
        fig = plt.gcf()
        axes = fig.get_axes()
        for ax in axes:
            ax.sharey(axes[1])


# TODO добавить scatter
# TODO добавить установку циклических параметров отрисовки
class VisualiserBigData:
    """Умная отрисовка данных из DataFrame"""

    def __init__(self, data: pd.DataFrame):
        """
        Инициализация с исходными данными
        Args:
            data (pd.DataFrame): данные для визуализации
        """
        self.data = data
        self.style = {
            'marker': DEFAULT_MARKER,
            'markersize': DEFAULT_MARKER_SIZE,
            'linestyle': DEFAULT_LINESTYLE,
            'alpha': DEFAULT_ALPHA
            }

        # по какой оси группируем данные
        self.shared_ax = 'Y'

    def set_style(self, **kwargs):
        self.style.update(**kwargs)


    def plot(self, x_col: str, y_cols: Union[str, List[str]], labels=None, **kwargs):
        """ отрисовка данных на одном графике

        Args:
            x_col (str): _description_
            y_cols (str): _description_
            label (_type_, optional): _description_. Defaults to None.
        """
        # style = {self.style, **kwargs}
        style = self.style | kwargs

        # сделать проверку размера labels
        # сделать проверку, что x_col не список

        if not isinstance(y_cols, list):
            y_cols = [y_cols]
        if labels is None:
            labels = [None] * len(y_cols)

        # для ленивого декоратора
        self.names_col_x = x_col
        self.names_col_y = y_cols

        for label, _y in zip(labels, y_cols):
            plt.plot(self.data[x_col], self.data[_y], label=label, **style)


    def multiplot(self, x_cols, y_cols, labels = None, split_ax=None, **kwargs):
        """ Отрисовка нескольких наборов данных по некольким осям

        Args:
            x (_type_): _description_
            y (_type_): _description_
            labels (_type_, optional): _description_. Defaults to None.
            split_ax (_type_, optional): _description_. По какой оси группировать данные. По умолчанию X.
        """
        style = self.style | kwargs
        # входящие аргументы должны быть/стать списками
        if not isinstance(x_cols, list):
            x_cols = [x_cols]
        if not isinstance(y_cols, list):
            y_cols = [y_cols]

        # определить по какой оси надо группировать данные. Если по x и по y много
        # данных, то группируем по Y
        if split_ax == 'X':
            self.shared_ax = 'X'
        elif split_ax == 'Y':
            self.shared_ax = 'Y'
        else: # определяем "автоматически"
            if len(x_cols) > 1:
                self.shared_ax = 'Y'
            else:
                self.shared_ax = 'X'

        # для ленивого декоратора
        self.names_col_x = x_cols
        self.names_col_y = y_cols

        #TODO проверить размерность labels

        # размерность подписей графиков
        if self.shared_ax == 'X':
            if labels is None:
                labels = x_cols
        else:
            if labels is None:
                labels = y_cols

        if self.shared_ax == 'X':
            for i, _x in enumerate(x_cols):
                for j, _y in enumerate(y_cols):
                    plt.subplot(*SIZE_SUBPLOT[len(y_cols)], j+1)
                    plt.plot(self.data[_x], self.data[_y], label=labels[i], **style)

        else:
            for i, _x in enumerate(x_cols):
                for j, _y in enumerate(y_cols):
                    plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i+1)
                    plt.plot(self.data[_x], self.data[_y], label=labels[j], **style)

        self._synchronize_axes_scales()


    def multiplot_by_group(self,
                           x_col: Union[str, List[str]],
                           y_col: Union[str, List[str]],
                           gr_col: str, **kwargs) -> None:
        """
        Строит сетку подграфиков, где на каждом подграфике отображаются кривые
        для всех групп из колонки gr_col.

        Args:
            x_col (str или список str): Имя(ена) колонок для оси X. Если передан список, создаётся несколько подграфиков.
            y_col (str или список str): Имя(ена) колонок для оси Y. Если передан список, создаётся несколько подграфиков.
            gr_col (str): Имя колонки, по значениям которой группируются линии.
            **kwargs: Дополнительные аргументы стиля для plt.plot (переопределяют self.style).
        """

        style = self.style | kwargs
        # входящие аргументы должны быть/стать списками
        if not isinstance(x_col, list):
            x_col = [x_col]
        if not isinstance(y_col, list):
            y_col = [y_col]

        # Проверка наличия колонок в данных
        required_cols = set([gr_col])
        if isinstance(x_col, list):
            required_cols.update(x_col)
        else:
            required_cols.add(x_col)
        if isinstance(y_col, list):
            required_cols.update(y_col)
        else:
            required_cols.add(y_col)

        missing = required_cols - set(self.data.columns)
        if missing:
            raise KeyError(f"Следующие колонки отсутствуют в данных: {missing}")

        # определить по какой оси надо группировать данные. Если по x и по y много
        # данных, то группируем по Y
        if len(x_col) > 1:
            self.shared_ax = 'Y'
        else:
            self.shared_ax = 'X'

        # для ленивого декоратора
        self.names_col_x = x_col
        self.names_col_y = y_col

        groups = self.data[gr_col].unique()
        if self.shared_ax == 'X':
            for gr in groups:
                df = self.data[self.data[gr_col] == gr]
                for i, _x in enumerate(x_col):
                    for j, _y in enumerate(y_col):
                        plt.subplot(*SIZE_SUBPLOT[len(y_col)], j+1)
                        plt.plot(df[_x], df[_y], **style)

        else:
            for gr in groups:
                df = self.data[self.data[gr_col] == gr]

                for i, _x in enumerate(x_col):
                    for j, _y in enumerate(y_col):
                        plt.subplot(*SIZE_SUBPLOT[len(x_col)], i+1)
                        plt.plot(df[_x], df[_y], **style)

        self._synchronize_axes_scales()

        # Добавляем общую легенду, если есть группы
        fig = plt.gcf()
        axes = fig.get_axes()
        if len(groups) > 0:
            # Берём handles и labels из первого подграфика
            handles, labels = axes[0].get_legend_handles_labels()
            fig.legend(handles, labels)


    def _get_discrete_colors(self, n):
        """Генерирует n дискретных цветов"""
        cmap = plt.cm.get_cmap('hsv')
        # cmap = plt.cm.get_cmap('tab20b')
        return cmap(np.linspace(0, 1, n))

    def scatter_colored(self, x_cols: str, y_col: str, colored_col: str, **kwargs):
        """_summary_

        Args:
            x_col (str): _description_
            y_col (str): _description_
            colored_param (str): _description_
        """
        style = self.style | kwargs
        style.pop('markersize', None)

        if not isinstance(x_cols, list):
            x_cols = [x_cols]

        self.shared_ax = 'Y'
        self.names_col_x = x_cols
        self.names_col_y = [y_col]

        for i, _x in enumerate(x_cols):
            print(i, _x)
            plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i+1)
            plt.scatter(self.data[_x], self.data[y_col], c=self.data[colored_col], cmap='viridis', **style)

        plt.colorbar(label='Значение показателя')


    def plot_discrete_colored(self, x_col: str, y_col: str, colored_param: str,
                               colors: Optional[List] = None, **kwargs):
        """ Двухмерные графики с раскраской по дискретным значениям третьего столбца.

        Каждому уникальному значению столбца colored_param сопоставляется свой
        цвет, и все точки этой группы рисуются одним цветом.

        ----------------------------------------
        Как задавать цвета
        ----------------------------------------

        По умолчанию цвета подбираются автоматически:
          - до 10 групп  — палитра `tab10` (10 ярких различимых цветов)
          - до 20 групп  — палитра `tab20`
          - больше 20    — палитра `hsv` (непрерывный спектр)

        Чтобы переопределить палитру по умолчанию, измените метод
        `_get_discrete_colors(n)` в классе VisualiserBigData — он
        принимает количество нужных цветов и возвращает список цветов.

        ----------------------------------------
        Свои цвета (параметр `colors`)
        ----------------------------------------

        Можно явно передать список цветов через параметр `colors`.
        Принимаются любые форматы matplotlib:
          - названия:  `'red'`, `'blue'`, `'green'`
          - сокращения: `'r'`, `'b'`, `'g'`, `'k'`, `'c'`, `'m'`, `'y'`
          - HEX-коды:  `'#ff0000'`, `'#00ff00'`, `'#0000ff'`
          - RGB/A кортежи: `(0.1, 0.2, 0.5)`, `(0.1, 0.2, 0.5, 0.8)`

        Если цветов в списке меньше, чем уникальных значений, они
        циклически повторяются.

        Примеры::

            # HEX-коды
            v.plot_discrete_colored('x', 'y', 'cat',
                                    colors=['#e6194b', '#3cb44b', '#ffe119'])

            # Названия цветов
            v.plot_discrete_colored('x', 'y', 'cat',
                                    colors=['red', 'blue', 'green'])

            # RGB кортежи
            v.plot_discrete_colored('x', 'y', 'cat',
                                    colors=[(0.8, 0.2, 0.2), (0.2, 0.6, 0.2)])

        Args:
            x_col (str):           название столбца с данными для оси x
            y_col (str):           название столбца с данными для оси y
            colored_param (str):   название столбца со значениями для подкраски,
                                   количество уникальных значений должно быть конечно.
            colors (list, optional): список цветов в любом формате matplotlib.
                                    Если не указан, цвета подбираются автоматически.
            **kwargs:              аргументы внешнего вида графика для mpl.plot()
        """
        style = self.style | kwargs
        unique_values = self.data[colored_param].unique()

        if colors is not None:
            color_cycle = itertools.cycle(colors)
            palette = [next(color_cycle) for _ in range(len(unique_values))]
        else:
            palette = self._get_discrete_colors(len(unique_values))

        for num, val in enumerate(unique_values):
            data_subset = self.data[self.data[colored_param] == val]
            if data_subset.empty:
                continue
            plt.plot(data_subset[x_col], data_subset[y_col],
                     color=palette[num],
                     label=f'{colored_param} = {val}',
                     **style)
        plt.legend()

    def plot_continuous_colored(self,
                                x_cols: Union[str, List[str]],
                                y_col: str,
                                color_col: str,
                                bins: int = 10, **kwargs):
        """
        Построение графика с непрерывной раскраской по третьей переменной.

        Args:
            x_col_name (str): имя столбца с данными для оси x
            y_col_name (str): имя столбца с данными для оси y
            color_col_name (str): имя столбца со значениями для подкраски маркеров
            bins (int): количество отрезков подкраски
            **kwargs: аргументы внешнего вида графика для mpl.plot()
        """
        style = self.style | kwargs

        cmap = plt.cm.get_cmap('cool')   #RdBu
        colors = cmap(np.linspace(0, 1, bins))

        d_min, d_max = self.data[color_col].min(), self.data[color_col].max()
        limits = np.linspace(d_min, d_max, bins + 1)

        if not isinstance(x_cols, list):
            x_cols = [x_cols]

        self.shared_ax = 'Y'
        self.names_col_x = x_cols
        self.names_col_y = [y_col]

        for i, _x in enumerate(x_cols):
            plt.subplot(*SIZE_SUBPLOT[len(x_cols)], i+1)

            for num in range(bins):
                lim_begin = limits[num]
                lim_end = limits[num + 1]
                filt = (self.data[color_col] >= lim_begin) & (self.data[color_col] < lim_end)
                data_subset = self.data[filt]
                if data_subset.empty:
                    continue
                plt.plot(data_subset[_x], data_subset[y_col],
                         color=colors[num],
                         label=f'{color_col}: {lim_begin:.3f} - {lim_end:.3f}',
                         **style)

        self._synchronize_axes_scales()


    def decorate(self, x_labels: list = None, y_labels: list = None,
                 legend: bool = False,
                 title: Union[str, List[str]] = '',
                 grid: bool = True,
                 show: bool = True,
                 file_name: str = None,
                 close: bool = False, **kwargs ):
        """
        Оформление графика для нескольких зависимостей — подписи осей, заголовка,
        легенда, сетка и возможность сохранения в файл.
        """
        fig = plt.gcf()
        # axes_ = fig.get_axes()
        axes = [ax for ax in plt.gcf().get_axes() if not hasattr(ax, '_colorbar')]

        if x_labels is None:
            x_labels = self.names_col_x
        if y_labels is None:
            y_labels = self.names_col_y

        if not isinstance(x_labels, list):
            x_labels = [x_labels]
        if not isinstance(y_labels, list):
            y_labels = [y_labels]

        # if len(x_labels) == len(axes) and len(y_labels) == len(axes):
        if self.shared_ax == 'X':
            x_labels = ', '.join(x_labels)
            x_labels = [x_labels] * len(axes)
        if self.shared_ax == 'Y':
            y_labels = ', '.join(y_labels)
            y_labels = [y_labels] * len(axes)

        #TODO в зависимости от оси выравнивания!!! Исправить!!!
        # assert len(x_labels) == len(axes)
        # assert len(y_labels) == len(axes)

        for i, ax in enumerate(axes):
            ax.set_xlabel(x_labels[i])
            ax.set_ylabel(y_labels[i])
            ax.grid(grid)
            if legend:
                # ax.legend(loc='best')
                ax.legend()

        if isinstance(title, list):
            for i in range(len(axes)):
                plt.title(title)
        else:
            plt.suptitle(title, fontsize=20)

        self._synchronize_axes_scales()

        if file_name:
            plt.savefig(file_name, **kwargs)
        if show:
            plt.show()
        if close:
            plt.close()


    def _synchronize_axes_scales(self):
        """ Синхронизировать масштаб по единой оси для нескольких графиков
        """
        fig = plt.gcf()
        # axes = fig.get_axes()
        axes = [ax for ax in plt.gcf().get_axes() if not hasattr(ax, '_colorbar')]
        if self.shared_ax == 'X':
            for ax in axes:
                ax.sharex(axes[0])
        else:
            for ax in axes:
                ax.sharey(axes[0])


def decorate_plot(xlabel: str = None,
                  ylabel: str = None,
                  title: str = None,
                  legend: bool = False,
                  file_name: str = None,
                  show: bool = True,
                  grid: bool = False,
                  close: bool = False):
    """
    Оформление графика — подписи осей, заголовка, легенда, сетка, возможность сохранить в файл.
    """
    if title:
        plt.title(title)
    # else:
    #     plt.title(f'{y_label}({x_label})  {title}')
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
