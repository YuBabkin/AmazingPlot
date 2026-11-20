"""
Класс VisualiserBigData для удобной отрисовки данных из DataFrame.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from mpl_toolkits.axes_grid1 import make_axes_locatable
from os import PathLike
from typing import Union, List

from ._layout import (
    SUBPLOT_LAYOUT,
    AxesResult,
    axis_for as _axis_for,
    axes_result,
    new_subplot,
    normalize_axes as _normalize_axes,
    validate_columns,
    visible_axes,
)

# Устаревший публичный алиас, оставлен для совместимости.
SIZE_SUBPLOT = SUBPLOT_LAYOUT


def _format_stat(value):
    """Коротко отформатировать число для подписи на графике."""
    if value and (abs(value) < 1e-2 or abs(value) >= 1e4):
        return f'{value:.3g}'
    return f'{value:.3f}'


def _normal_params(values):
    """Вычислить параметры нормального закона по входным данным.

    Args:
        values (array-like): значения выборки.

    Returns:
        tuple[float, float, int] | None: среднее, СКО (ddof=1) и объём
        выборки после исключения неконечных значений; None, если данных
        меньше двух или СКО не положительно.
    """
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    n = len(values)
    if n < 2:
        return None

    mu = float(np.mean(values))
    sigma = float(np.std(values, ddof=1))
    if not np.isfinite(mu) or not np.isfinite(sigma) or sigma <= 0:
        return None
    return mu, sigma, n


def _normal_curve(params, edges, ax=None, density=False, **kwargs):
    """Построить кривую нормального закона в масштабе гистограммы.

    Args:
        params (tuple[float, float, int]): среднее, СКО и объём выборки,
            возвращённые функцией _normal_params.
        edges (array-like): границы бинов гистограммы.
        ax (Axes, optional): оси для отрисовки. Если не переданы,
            кривая рисуется на текущих осях matplotlib.
        density (bool): если True, строить плотность вероятности; иначе —
            ожидаемые частоты для объёма выборки из params.
        **kwargs: параметры plt.plot.

    Returns:
        tuple[np.ndarray, np.ndarray]: координаты x и y кривой.
    """
    mu, sigma, n = params
    edges = np.asarray(edges, dtype=float)
    x = np.linspace(edges[0], edges[-1], 256)
    pdf = (np.exp(-0.5 * ((x - mu) / sigma) ** 2)
           / (sigma * np.sqrt(2 * np.pi)))
    y = pdf if density else pdf * n * np.mean(np.diff(edges))

    if ax is not None:
        ax.plot(x, y, **kwargs)
    else:
        plt.plot(x, y, **kwargs)
    return x, y


def _normalize_labels(labels, default, expected):
    """Привести подписи к списку нужной длины."""
    if labels is None:
        labels = default
    elif isinstance(labels, str):
        labels = [labels]
    else:
        labels = list(labels)

    if len(labels) != expected:
        raise ValueError(
            f'Передано подписей: {len(labels)}, требуется: {expected}'
        )
    return labels


def _quantile_clip(values, q):
    """Оставить центральные q данных, отбросив хвосты.

    Границы: Q((1 - q) / 2) и Q((1 + q) / 2). При q = 1 значения
    возвращаются без изменений.

    Args:
        values (array-like): значения выборки.
        q (float): доля данных, остающаяся в центре (0 < q <= 1).

    Returns:
        array-like: значения внутри квантильных границ; неконечные
        значения исключаются при q < 1.
    """
    if q >= 1:
        return values
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if values.size:
        lo, hi = np.quantile(values, [(1 - q) / 2, (1 + q) / 2])
        values = values[(values >= lo) & (values <= hi)]
    return values


class VisualiserBigData:
    """Умная отрисовка данных из DataFrame или CSV-файла."""

    def __init__(self, data: Union[pd.DataFrame, str, PathLike],
                 **read_csv_kwargs):
        """
        Инициализация визуализатора.

        Args:
            data (pd.DataFrame | str | os.PathLike): данные для визуализации
                или путь к CSV-файлу.
            **read_csv_kwargs: параметры pd.read_csv; используются только
                при передаче пути к файлу.

        Raises:
            TypeError: если data не DataFrame и не путь к CSV-файлу, либо
                параметры pd.read_csv переданы вместе с готовым DataFrame.
        """
        if isinstance(data, pd.DataFrame):
            if read_csv_kwargs:
                raise TypeError(
                    'Параметры pd.read_csv нельзя передавать вместе '
                    'с готовым DataFrame'
                )
            self.data = data
        elif isinstance(data, (str, PathLike)):
            self.data = self._read_csv(data, **read_csv_kwargs)
        else:
            raise TypeError(
                'data должен быть DataFrame или путём к CSV-файлу, '
                f'получено: {type(data).__name__}'
            )
        self.style = {
            'marker': '+',
            'markersize': 8,
            'linestyle': 'None',
            'alpha': 0.7,
        }
        self.hist_params = {
            'bins': 50,
            'range': None,
            'density': False,
            'histtype': 'bar',
            'cumulative': False,
            'log': False,
            'stacked': False,
            'alpha': 0.6,
        }
        self.shared_ax = 'Y'
        self.names_col_x = []
        self.names_col_y = []


    @staticmethod
    def _read_csv(file_name, **kwargs):
        """Прочитать CSV, автоматически определяя разделитель по умолчанию."""
        if 'sep' not in kwargs and 'delimiter' not in kwargs:
            kwargs['sep'] = None
        if kwargs.get('sep') is None:
            kwargs.setdefault('engine', 'python')
        return pd.read_csv(file_name, **kwargs)


    @classmethod
    def read_csv(cls, file_name, **kwargs):
        """
        Создать визуализатор из CSV-файла.

        Args:
            file_name (str | os.PathLike): путь к CSV-файлу.
            **kwargs: параметры pd.read_csv (sep, usecols, dtype и др.).
                По умолчанию разделитель определяется автоматически.

        Returns:
            VisualiserBigData: визуализатор с прочитанными данными.
        """
        return cls(cls._read_csv(file_name, **kwargs))


    def set_style(self, **kwargs):
        """
        Обновить стиль отрисовки, сохранив его для следующих вызовов.

        Поддерживаются короткие псевдонимы matplotlib: ms, mec, mfc, mew,
        ls, lw.

        Args:
            **kwargs: параметры стиля matplotlib (marker, markersize,
                linestyle, alpha и др.).
        """
        aliases = {'ms': 'markersize', 'mec': 'markeredgecolor',
                   'mfc': 'markerfacecolor', 'mew': 'markeredgewidth',
                   'ls': 'linestyle', 'lw': 'linewidth'}
        for alias, canonical in aliases.items():
            if alias in kwargs:
                kwargs[canonical] = kwargs.pop(alias)
        self.style.update(**kwargs)


    def set_hist_style(self, **kwargs):
        """
        Обновить настройки гистограмм, сохранив их для следующих вызовов.

        Args:
            **kwargs: параметры plt.hist (bins, range, density, histtype,
                cumulative, log, stacked, alpha и др.).
        """
        self.hist_params.update(**kwargs)


    def plot(self, x_cols, y_cols, labels=None, shared_ax=None, ax=None,
             **kwargs) -> AxesResult:
        """
        Построить один или несколько подграфиков по колонкам DataFrame.

        При одном x и нескольких y с shared_ax='Y' все кривые рисуются
        на одной оси. Иначе каждая пара x/y раскладывается по сетке
        подграфиков: по строкам при shared_ax='X', по столбцам при 'Y'.

        Args:
            x_cols (str | List[str]): колонка(и) для оси X.
            y_cols (str | List[str]): колонка(и) для оси Y.
            labels: подписи кривых; по умолчанию имена колонок. При
                shared_ax='X' — имена колонок X, если X-колонок несколько,
                иначе имена колонок Y; при shared_ax='Y' — имена колонок Y.
            shared_ax ('X' | 'Y' | None): по какой оси группировать
                подграфики; None — не менять режим предыдущего вызова
                (по умолчанию 'Y').
            ax (Axes | sequence[Axes], optional): готовые оси. Если
                передана одна ось, все кривые рисуются на ней.
            **kwargs: дополнительные параметры стиля.

        Returns:
            Axes | numpy.ndarray: одна ось или массив осей — как у
            plt.subplots.
        """
        style = self.style | kwargs
        axes = _normalize_axes(ax)
        result_axes = []
        if not isinstance(x_cols, list):
            x_cols = [x_cols]
        if not isinstance(y_cols, list):
            y_cols = [y_cols]
        validate_columns(self.data, *x_cols, *y_cols)

        # по какой оси группировать данные?
        if shared_ax == 'X':
            self.shared_ax = 'X'
        elif shared_ax == 'Y':
            self.shared_ax = 'Y'

        # запомнить название колонок, что бы потом подписать оси графиков
        self.names_col_x = x_cols
        self.names_col_y = y_cols

        # В режиме 'X' подграфик соответствует колонке Y: если кривых
        # на нём несколько (несколько X), подписи берутся по x_cols,
        # иначе у подграфика одна кривая и подпись — по y_cols.
        if self.shared_ax == 'X':
            labels_by_x = len(x_cols) > 1
            label_cols = x_cols if labels_by_x else y_cols
        else:
            labels_by_x = False
            label_cols = y_cols
        labels = _normalize_labels(labels, label_cols, len(label_cols))

        if self.shared_ax == 'X':
            for i, _x in enumerate(x_cols):
                for j, _y in enumerate(y_cols):
                    if axes is None:
                        target = new_subplot(len(y_cols), j)
                    else:
                        target = _axis_for(axes, j)
                    result_axes.append(target)
                    label = labels[i] if labels_by_x else labels[j]
                    target.plot(self.data[_x], self.data[_y], label=label,
                                **style)
        else:
            for i, _x in enumerate(x_cols):
                for j, _y in enumerate(y_cols):
                    if axes is None:
                        target = new_subplot(len(x_cols), i)
                    else:
                        target = _axis_for(axes, i)
                    result_axes.append(target)
                    target.plot(self.data[_x], self.data[_y], label=labels[j],
                                **style)

        self._synchronize_axes_scales(axes)
        return axes_result(result_axes)

    def plot_by_group(self,
                      x_col: Union[str, List[str]],
                      y_col: Union[str, List[str]],
                      gr_col: str, ax=None, **kwargs) -> AxesResult:
        """
        Построить подграфики с разбиением данных по значениям колонки.

        Для каждого уникального значения gr_col рисуется отдельная кривая
        (одна линия на группу); цвет берётся из палитры hsv или из colors.
        Строки с пропусками в gr_col не входят в группы и рисуются
        отдельными серыми точками.

        Args:
            x_col (str | List[str]): колонка(и) для оси X.
            y_col (str | List[str]): колонка(и) для оси Y.
            gr_col (str): колонка для группировки данных.
            colors (list, optional): цвета групп; по умолчанию палитра hsv.
            ax (Axes | sequence[Axes], optional): готовые оси. Если
                передана одна ось, все группы рисуются на ней.
            **kwargs: дополнительные параметры стиля.

        Raises:
            KeyError: если хотя бы одна из колонок отсутствует в данных.

        Returns:
            Axes | numpy.ndarray: одна ось или массив осей — как у
            plt.subplots.
        """
        colors = kwargs.pop('colors', None)
        style = self.style | kwargs
        axes = _normalize_axes(ax)
        result_axes = []
        style.pop('color', None)
        if not isinstance(x_col, list):
            x_col = [x_col]
        if not isinstance(y_col, list):
            y_col = [y_col]

        validate_columns(self.data, gr_col, *x_col, *y_col)

        self.shared_ax = 'Y' if len(x_col) > 1 else 'X'
        self.names_col_x = x_col
        self.names_col_y = y_col

        groups = self.data[gr_col].dropna().unique()
        if colors is None:
            cmap = plt.colormaps['hsv']
            colors = cmap(np.linspace(0, 1, len(groups)))
        elif isinstance(colors, str):
            colors = [colors]
        else:
            colors = list(colors)
        if len(groups) and len(colors) == 0:
            raise ValueError('colors не может быть пустым')
        group_colors = [colors[num % len(colors)]
                        for num in range(len(groups))]

        # Срезы по группам считаем один раз, а не в цикле по подграфикам.
        group_data = [(gr, self.data[self.data[gr_col] == gr])
                      for gr in groups]

        missing = self.data[self.data[gr_col].isna()]
        missing_style = {
            'marker': 'o',
            's': (style.get('markersize') or 8) ** 2,
            'alpha': style.get('alpha', 0.7),
            'color': 'gray',
            'zorder': 3,
        }

        if self.shared_ax == 'X':
            for _x in x_col:
                for j, _y in enumerate(y_col):
                    if axes is None:
                        target = new_subplot(len(y_col), j)
                    else:
                        target = _axis_for(axes, j)
                    result_axes.append(target)
                    for (gr, df), color in zip(group_data, group_colors):
                        target.plot(df[_x], df[_y], label=gr,
                                    color=color, **style)
                    if not missing.empty:
                        target.scatter(missing[_x], missing[_y],
                                       **missing_style)
        else:
            for i, _x in enumerate(x_col):
                for _y in y_col:
                    if axes is None:
                        target = new_subplot(len(x_col), i)
                    else:
                        target = _axis_for(axes, i)
                    result_axes.append(target)
                    for (gr, df), color in zip(group_data, group_colors):
                        target.plot(df[_x], df[_y], label=gr,
                                    color=color, **style)
                    if not missing.empty:
                        target.scatter(missing[_x], missing[_y],
                                       **missing_style)

        self._synchronize_axes_scales(axes)
        return axes_result(result_axes)

    def hist(self, cols, shared_ax=None, labels=None, ax=None,
             same_scale=False, show_norm=False, q=1.0, **kwargs) -> AxesResult:
        """
        Построить гистограммы распределения значений колонок.

        При shared_ax='X' все колонки рисуются на одной оси (удобно
        сравнивать распределения). При shared_ax='Y' для каждой колонки
        создаётся отдельный подграфик. Настройки берутся из self.hist_params
        и переопределяются kwargs.

        Args:
            cols (str | List[str]): колонка(и) для построения гистограмм.
            shared_ax ('X' | 'Y' | None): 'X' — наложить все колонки на одну
                ось; 'Y' — подграфик на каждую колонку; None — не менять
                режим предыдущего вызова (по умолчанию 'Y').
            labels: подписи; по умолчанию имена колонок.
            ax (Axes | sequence[Axes], optional): готовые оси. Если
                передана одна ось, все гистограммы рисуются на ней.
            same_scale (bool): если True, на всех гистограммах выставляются
                одинаковые пределы по осям X и Y. По умолчанию False.
            show_norm (bool): если True, поверх каждой гистограммы рисуется
                кривая нормального закона с заливкой ±1σ/±2σ и подписью
                параметров (среднее и СКО). По умолчанию False.
            q (float): доля данных, остающаяся в центре распределения
                (0 < q <= 1). Перед построением отбрасываются значения
                ниже Q((1 - q) / 2) и выше Q((1 + q) / 2); для каждой
                колонки границы считаются отдельно. По умолчанию 1 —
                фильтрация не выполняется.
            **kwargs: параметры plt.hist (bins, density, histtype и др.).

        Returns:
            Axes | numpy.ndarray: одна ось или массив осей — как у
            plt.subplots.
        """
        if not 0 < q <= 1:
            raise ValueError(
                f'q должен быть в диапазоне (0, 1], получено: {q}'
            )

        hist_kwargs = self.hist_params | kwargs
        axes = _normalize_axes(ax)
        result_axes = []
        if not isinstance(cols, list):
            cols = [cols]
        validate_columns(self.data, *cols)
        labels = _normalize_labels(labels, cols, len(cols))

        value_name = ('Плотность' if hist_kwargs.get('density')
                      else 'Количество')
        self.names_col_x = ['Значение']
        self.names_col_y = [value_name]

        if shared_ax == 'X':
            self.shared_ax = 'X'
        if shared_ax == 'Y':
            self.shared_ax = 'Y'

        # В режиме 'X' все гистограммы рисуются на одной оси — создаём
        # её один раз, а не на каждую колонку.
        shared_target = (plt.subplot(1, 1, 1)
                         if axes is None and self.shared_ax == 'X' else None)

        # Прозрачность заливки под кривой нормального закона:
        # в пределах ±1σ и ±2σ (заливка идёт до оси Y = 0).
        fill_alpha_1sigma = 0.35
        fill_alpha_2sigma = 0.15

        for i, (label, col) in enumerate(zip(labels, cols)):
            if axes is None:
                if shared_target is not None:
                    target = shared_target
                else:
                    target = new_subplot(len(cols), i)
            else:
                target = _axis_for(axes, 0 if self.shared_ax == 'X' else i)

            values = _quantile_clip(self.data[col], q)
            result_axes.append(target)
            result = target.hist(values, label=label, **hist_kwargs)
            if isinstance(result, tuple):
                _, bin_edges, patches = result
                edges = np.asarray(bin_edges, dtype=float)
            else:
                patches = result
                edges = None
            if not show_norm:
                continue

            # Для накопленных, логарифмических и сгруппированных гистограмм
            # нормальное приближение не строится.
            if (hist_kwargs.get('cumulative') or hist_kwargs.get('log')
                    or hist_kwargs.get('stacked')):
                continue

            params = _normal_params(values)
            if params is None:
                continue
            mu, sigma, n = params

            # Кривая нормального закона в масштабе гистограммы. Рёбра бинов
            # берём у matplotlib — они точно совпадают со столбцами и не
            # требуют повторного прохода по данным.
            if edges is None or edges.size < 2:
                edges = np.histogram_bin_edges(
                    values, bins=hist_kwargs.get('bins', 50),
                    range=hist_kwargs.get('range'))
            # Цвет кривой и заливки — как у столбцов гистограммы.
            color = None
            if len(patches):
                patch = patches[0]
                color = patch.get_facecolor()
                if len(color) == 4 and color[3] == 0:
                    color = patch.get_edgecolor()
                elif len(color) == 4:
                    color = color[:3] + (1.0,)

            x, y = _normal_curve(
                params, edges, ax=target,
                density=hist_kwargs.get('density'),
                color=color, linewidth=2, marker='')

            # Дальние полосы (±2σ) рисуем первыми, ближние (±1σ) — поверх них.
            for n_sigma, alpha in ((2, fill_alpha_2sigma),
                                   (1, fill_alpha_1sigma)):
                mask = np.abs(x - mu) <= n_sigma * sigma
                target.fill_between(x[mask], y[mask], 0,
                                    color=color, alpha=alpha, linewidth=0)

            # Подпись параметров нормального закона: у каждой гистограммы
            # свой текст, поэтому при совмещении они идут столбиком.
            n_texts = sum(1 for text in target.texts
                          if text.get_gid() == 'norm_params')
            target.text(0.02, 0.97 - 0.17 * n_texts,
                        f'$\\mu$ = {_format_stat(mu)}\n'
                        f'$\\sigma$ = {_format_stat(sigma)}\n'
                        f'$N$ = {n}',
                        transform=target.transAxes, ha='left', va='top',
                        fontsize=9, gid='norm_params',
                        bbox=dict(boxstyle='round,pad=0.3', facecolor='white',
                                  alpha=0.75, edgecolor='none'))

        self._synchronize_axes_scales(axes)

        if same_scale:
            self._equalize_hist_scales(axes)

        return axes_result(result_axes)


    @staticmethod
    def _equalize_hist_scales(axes=None):
        """Выставить одинаковые пределы X и Y на всех гистограммах.

        Если оси не переданы, используются все оси текущей фигуры
        (кроме colorbar).
        """
        if axes is None:
            axes = visible_axes()
        if len(axes) < 2:
            return

        x_limits = [ax.get_xlim() for ax in axes]
        y_limits = [ax.get_ylim() for ax in axes]
        x_min = min(lo for lo, _ in x_limits)
        x_max = max(hi for _, hi in x_limits)
        y_min = min(lo for lo, _ in y_limits)
        y_max = max(hi for _, hi in y_limits)

        for ax in axes:
            ax.set_xlim(x_min, x_max)
            ax.set_ylim(y_min, y_max)

    def plothist(self, x_col: str, y_col: str, bins=None,
                 hist_kwargs=None, ax=None, **kwargs) -> AxesResult:
        """
        Совмещённый график зависимости и гистограммы.

        Слева строится график y_col(x_col), справа — горизонтальная
        гистограмма распределения y_col. Оси располагаются рядом и не
        перекрываются. Настройки гистограммы берутся из self.hist_params
        и переопределяются hist_kwargs.

        Если текущая фигура уже занята другими подграфиками, для
        совмещённого графика создаётся новая фигура, чтобы гистограмма
        не накладывалась на них. Повторные вызовы без ax на той же фигуре
        рисуются на общих осях (серия накладывается на один график).

        Args:
            x_col (str): колонка для оси X.
            y_col (str): колонка для оси Y и для гистограммы.
            bins (int | sequence, optional): число бинов или границы бинов
                для гистограммы; переопределяет self.hist_params['bins'].
            hist_kwargs (dict, optional): параметры plt.hist.
            ax (Axes | sequence[Axes], optional): одна ось — рядом с ней
                создаётся ось для гистограммы; две оси — используются как
                график и гистограмма соответственно.
            **kwargs: дополнительные параметры стиля графика.

        Returns:
            numpy.ndarray: массив из двух осей — [ось графика, ось
            гистограммы].
        """
        validate_columns(self.data, x_col, y_col)
        style = self.style | kwargs
        hist_params = self.hist_params | (hist_kwargs or {})
        if bins is not None:
            hist_params['bins'] = bins
        hist_params['orientation'] = 'horizontal'

        self.shared_ax = 'Y'
        y_name = 'density' if hist_params.get('density') else 'count'
        self.names_col_x = [x_col, y_name]
        self.names_col_y = [y_col]

        axes = _normalize_axes(ax)
        if axes is not None:
            if len(axes) == 1:
                ax = axes[0]
                fig = ax.figure
                if ax not in fig.axes:
                    raise ValueError(
                        'Переданная ось не принадлежит фигуре'
                    )

                # Для одной оси создаём соседнюю ось гистограммы.
                # Важно делить Y, а не X: у горизонтальной гистограммы
                # по X откладывается количество.
                ax_hist = self._get_plothist_hist_axes(ax)
                if ax_hist is None:
                    divider = make_axes_locatable(ax)
                    ax_hist = divider.append_axes(
                        'right', size='35%', pad=0.1, sharey=ax
                    )
                    ax._plothist_hist_ax = ax_hist
            elif len(axes) == 2:
                ax, ax_hist = axes
                if ax.figure is not ax_hist.figure:
                    raise ValueError(
                        'Оси графика и гистограммы должны быть '
                        'в одной фигуре'
                    )
                if not ax_hist.get_shared_y_axes().joined(ax, ax_hist):
                    ax_hist.sharey(ax)
            else:
                raise ValueError(
                    'plothist принимает одну ось или две оси '
                    '(график и гистограмма)'
                )
        else:
            fig = plt.gcf()
            cached = getattr(fig, '_plothist_axes', None)
            if cached is not None and all(
                    axis in fig.axes for axis in cached):
                ax, ax_hist = cached
            else:
                # Если фигура уже занята посторонними осями, начинаем
                # новую: иначе гистограмма перекроет существующие
                # подграфики.
                ax = ax_hist = None
                if fig.axes:
                    fig = plt.figure()

            # Два графика в одном окне: слева зависимость (2/3), справа
            # гистограмма (1/3). Оси переиспользуются: повторные вызовы
            # рисуются на том же окне.
            if ax is None:
                gs = fig.add_gridspec(1, 2, width_ratios=[2, 1])
                ax = fig.add_subplot(gs[0, 0])
                ax_hist = fig.add_subplot(gs[0, 1], sharey=ax)
                fig._plothist_axes = (ax, ax_hist)

        plt.sca(ax)

        ax.plot(self.data[x_col], self.data[y_col], **style)
        ax_hist.hist(self.data[y_col], **hist_params)
        ax_hist.tick_params(labelleft=False)

        self._synchronize_axes_scales([ax])
        return axes_result([ax, ax_hist])

    @staticmethod
    def _get_plothist_hist_axes(ax):
        """Вернуть ранее созданную ось гистограммы для переданной оси."""
        ax_hist = getattr(ax, '_plothist_hist_ax', None)
        if (ax_hist is not None
                and ax_hist.figure is ax.figure
                and ax_hist in ax.figure.axes):
            return ax_hist
        return None

    def scatter_colored(self, x_cols: str, y_col: str,
                        colored_col: str, ax=None, **kwargs) -> AxesResult:
        """
        Построить точечные графики с раскраской точек по числовой колонке.

        Для каждой колонки из x_cols создаётся отдельный подграфик;
        цвет точек задаётся непрерывной шкалой cmap='prism' по значениям
        colored_col, справа добавляется colorbar.

        Args:
            x_cols (str | List[str]): колонка(и) для оси X.
            y_col (str): колонка для оси Y.
            colored_col (str): колонка, по значениям которой красятся точки.
            ax (Axes | sequence[Axes], optional): готовые оси. Если
                передана одна ось, все точки рисуются на ней.
            **kwargs: дополнительные параметры стиля.

        Returns:
            Axes | numpy.ndarray: одна ось или массив осей графиков;
            colorbar в результат не входит.
        """
        cmap = plt.colormaps['prism']
        style = self.style | kwargs
        axes = _normalize_axes(ax)
        result_axes = []
        style.pop('markersize', None)

        if not isinstance(x_cols, list):
            x_cols = [x_cols]
        validate_columns(self.data, *x_cols, y_col, colored_col)

        self.shared_ax = 'Y'
        self.names_col_x = x_cols
        self.names_col_y = [y_col]

        mappable = None
        for i, _x in enumerate(x_cols):
            if axes is None:
                target = new_subplot(len(x_cols), i)
            else:
                target = _axis_for(axes, i)
            result_axes.append(target)
            mappable = target.scatter(
                self.data[_x], self.data[y_col],
                c=self.data[colored_col], cmap=cmap, **style
            )

        if mappable is None:
            return axes_result(result_axes)

        if axes is None:
            plt.colorbar(mappable, label='Значение показателя')
        else:
            plt.colorbar(mappable, label='Значение показателя', ax=axes)

        self._synchronize_axes_scales(axes)
        return axes_result(result_axes)

    def plot_box(self, col_group, cols_x, ax=None, **kwargs) -> AxesResult:
        """
        Построить коробчатые диаграммы с группировкой по значениям колонки.

        Значения col_group откладываются по оси X, значения колонок из
        cols_x — по оси Y. Для каждого уникального значения col_group
        рисуется отдельная коробочка. Если cols_x — список, для каждой
        колонки создаётся отдельный подграфик в текущей фигуре.

        Args:
            col_group (str): колонка группировки; её значения идут по X.
            cols_x (str | List[str]): колонка(и) со значениями для
                коробочек (ось Y).
            ax (Axes | sequence[Axes], optional): готовые оси. Для
                нескольких колонок нужно передать не меньше осей, чем
                колонок; одна ось допустима только для одной колонки.
            **kwargs: параметры Axes.boxplot (notch, showfliers,
                patch_artist, widths и др.).

        Returns:
            Axes | numpy.ndarray: одна ось или массив осей — как у
            plt.subplots.

        Raises:
            KeyError: если хотя бы одна колонка отсутствует в данных.
            ValueError: если для нескольких колонок передана одна ось.
        """
        if not isinstance(cols_x, list):
            cols_x = [cols_x]
        validate_columns(self.data, col_group, *cols_x)

        axes = _normalize_axes(ax)
        if axes is not None and len(axes) == 1 and len(cols_x) > 1:
            raise ValueError(
                'Для нескольких колонок передайте несколько осей '
                'или не передавайте ax'
            )

        groups = self.data[col_group].dropna().unique()
        labels = [str(group) for group in groups]
        grouped = self.data[self.data[col_group].notna()]
        group_frames = [grouped[grouped[col_group] == group]
                        for group in groups]

        self.shared_ax = 'X'
        self.names_col_x = [col_group]
        self.names_col_y = cols_x

        result_axes = []
        for i, col in enumerate(cols_x):
            if axes is None:
                target = new_subplot(len(cols_x), i)
            else:
                target = _axis_for(axes, i)
            result_axes.append(target)

            values = []
            for frame in group_frames:
                data = frame[col].to_numpy(dtype=float)
                values.append(data[np.isfinite(data)])

            if values:
                box_kwargs = {'orientation': 'vertical',
                              'tick_labels': labels}
                box_kwargs.update(kwargs)
                target.boxplot(values, **box_kwargs)
                plt.setp(target.get_xticklabels(), rotation=45,
                         ha='right', rotation_mode='anchor')
            else:
                target.set_xticks([])

        if not result_axes:
            return axes_result(result_axes)

        self._synchronize_axes_scales(axes)
        return axes_result(result_axes)

    def decorate(self, x_labels: list = None, y_labels: list = None,
                 legend: bool = False,
                 title: Union[str, List[str]] = '',
                 grid: bool = True,
                 show: bool = True,
                 file_name: str = None,
                 close: bool = False, ax=None, **kwargs) -> AxesResult:
        """
        Оформить построенные графики: подписи, легенда, заголовок, сетка.

        Args:
            x_labels: подписи оси X (по умолчанию — колонки последнего plot).
            y_labels: подписи оси Y (по умолчанию — колонки последнего plot).
            legend (bool): показать общую легенду без дублей.
            title (str | List[str]): заголовок; список — заголовок
                на каждый подграфик.
            grid (bool): показывать сетку.
            show (bool): вызвать plt.show().
            file_name (str, optional): путь для сохранения рисунка.
            close (bool): закрыть рисунок после отображения.
            ax (Axes | sequence[Axes], optional): оформляемые оси.
                По умолчанию — все оси текущей фигуры, кроме colorbar.
            **kwargs: дополнительные аргументы plt.savefig().

        Returns:
            Axes | numpy.ndarray: оформленные оси; colorbar не входит.
        """
        axes = _normalize_axes(ax)
        if axes is None:
            axes = visible_axes()
        if not axes:
            return axes_result(axes)

        if x_labels is None:
            x_labels = self.names_col_x
        if y_labels is None:
            y_labels = self.names_col_y

        if not isinstance(x_labels, list):
            x_labels = [x_labels]
        if not isinstance(y_labels, list):
            y_labels = [y_labels]

        if self.shared_ax == 'X':
            x_labels = [', '.join(x_labels)] * len(axes)
        if self.shared_ax == 'Y':
            y_labels = [', '.join(y_labels)] * len(axes)

        x_labels = self._match_labels(x_labels, len(axes))
        y_labels = self._match_labels(y_labels, len(axes))

        for i, ax in enumerate(axes):
            ax.set_xlabel(x_labels[i])
            ax.set_ylabel(y_labels[i])
            ax.grid(grid)

        if legend:
            handles = []
            labels = []
            seen = set()
            for ax in axes:
                for h, l in zip(*ax.get_legend_handles_labels()):
                    if l not in seen:
                        handles.append(h)
                        labels.append(l)
                        seen.add(l)
            fig = axes[0].figure
            for old_legend in list(fig.legends):
                if getattr(old_legend, '_amazing_plot_legend', False):
                    old_legend.remove()
            if handles:
                fig_legend = fig.legend(handles, labels)
                fig_legend._amazing_plot_legend = True

        if isinstance(title, (list, tuple)):
            if title:
                for i, ax in enumerate(axes):
                    ax.set_title(title[i] if i < len(title) else title[-1])
        elif title:
            axes[0].figure.suptitle(title)

        self._synchronize_axes_scales(axes)

        if file_name:
            save_kwargs = {'bbox_inches': 'tight', 'dpi': 100}
            save_kwargs.update(kwargs)
            axes[0].figure.savefig(file_name, **save_kwargs)
            print(f'График сохранён: {file_name}')
        if show:
            plt.show()
        if close:
            plt.close(axes[0].figure)

        return axes_result(visible_axes(axes))

    @staticmethod
    def _match_labels(labels, n_axes):
        """ Дополнить список подписей до числа осей последним значением.

        Если осей больше, чем подписей, недостающие берутся из последней
        подписи; пустой список заменяется пустыми строками.
        """
        if not labels:
            return [''] * n_axes
        if len(labels) < n_axes:
            labels = labels + [labels[-1]] * (n_axes - len(labels))
        return labels

    def _synchronize_axes_scales(self, axes=None):
        """
        Синхронизировать масштабы осей всех подграфиков текущей фигуры.

        При shared_ax='X' общей становится ось X, иначе — ось Y.
        Colorbar из обработки исключаются.
        """
        if axes is None:
            axes = visible_axes()
        if not axes:
            return
        ref = axes[0]
        if self.shared_ax == 'X':
            shared = ref.get_shared_x_axes()
            for ax in axes:
                if not shared.joined(ax, ref):
                    ax.sharex(ref)
        else:
            shared = ref.get_shared_y_axes()
            for ax in axes:
                if not shared.joined(ax, ref):
                    ax.sharey(ref)


    def plot_group_box_plot(self,path='IMG/'):
        # функция для отрисовки усатых коробочек
        # необходимо добавить её вызов в plotting.py
        print(self.data.columns)
        # for ['dR'б'dEpsilon', 'dTheta', 'dR1']
        plt.clf()
        data_boxes_dR, data_boxes_dE, data_boxes_dT, data_boxes_dr1 = [],[],[],[]
        labels = []
        for n_norad in self.data['numberNORAD'].unique():
            v_norad = self.data[self.data["numberNORAD"] == n_norad]
            data_boxes_dR.append(v_norad['dR'])
            data_boxes_dE.append(v_norad['dEpsilon'])
            data_boxes_dT.append(v_norad['dTheta'])
            data_boxes_dr1.append(v_norad['dR1'])
            labels.append(str(n_norad))

        fig, axs = plt.subplots(2, 2, figsize=(14, 10)) #сетка

        axs[0, 0].boxplot(data_boxes_dR, labels=labels)
        axs[0, 0].set_title("Распределение dR")
        axs[0, 0].set_xlabel("Номер NORAD")
        axs[0, 0].set_xticklabels(labels, rotation=45, ha='right')

        axs[0, 1].boxplot(data_boxes_dE, labels=labels)
        axs[0, 1].set_title("Распределение dEpsilon")
        axs[0, 1].set_xlabel("Номер NORAD")
        axs[0, 1].set_xticklabels(labels, rotation=45, ha='right')

        axs[1, 0].boxplot(data_boxes_dT, labels=labels)
        axs[1, 0].set_title("Распределение dTheta")
        axs[1, 0].set_xlabel("Номер NORAD")
        axs[1, 0].set_xticklabels(labels, rotation=45, ha='right')

        axs[1, 1].boxplot(data_boxes_dr1, labels=labels)
        axs[1, 1].set_title("Распределение dR1")
        axs[1, 1].set_xlabel("Номер NORAD")
        axs[1, 1].set_xticklabels(labels, rotation=45, ha='right')
        fig.tight_layout()



        # plt.boxplot(data_boxes, labels=labels)
        # plt.title("Распределение ошибок (Boxplot)")
        # plt.xlabel("Номер NORAD")

        # plt.ylabel("Значение ошибки")
        # # plt.show()

        # plt.savefig(f'{path}aaaaaaaaaaaalol.png')
        fig.savefig(f'{path}/aaaaaaaaaaaalol.png')
        print(f'тест-3{path}')

        plt.close(fig)
