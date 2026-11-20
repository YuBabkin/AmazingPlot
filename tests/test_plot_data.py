"""Smoke-тесты для amazing_plot.plot_data.VisualiserBigData.

Графики строятся в неинтерактивном режиме Agg, файлы сохраняются
во временный каталог pytest.
"""

import matplotlib

matplotlib.use('Agg')

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest
from matplotlib.axes import Axes

from amazing_plot import set_style
from amazing_plot.plot_data import VisualiserBigData


@pytest.fixture(autouse=True)
def _clean_state():
    """Сбросить стиль и закрыть фигуры до и после каждого теста."""
    set_style('white')
    plt.close('all')
    yield
    plt.close('all')


@pytest.fixture()
def data():
    rng = np.random.default_rng(0)
    return pd.DataFrame({
        'a': rng.normal(0, 1, 400),
        'b': rng.normal(5, 2, 400),
        'c': rng.normal(-3, 0.5, 400),
        'g': np.tile(['g1', 'g2'], 200),
    })


def _norm_curves(ax):
    """Линии нормального закона (у них больше двух точек)."""
    return [line for line in ax.get_lines() if len(line.get_xdata()) > 2]


def test_hist_show_norm_draws_curve_fill_and_params(data):
    """show_norm=True: кривая, две заливки (±1σ, ±2σ) и подпись параметров."""
    VisualiserBigData(data).hist(['a'], shared_ax='X', bins=20,
                                 show_norm=True)

    ax = plt.gca()
    assert len(_norm_curves(ax)) == 1
    assert len(ax.collections) == 2

    fills = list(ax.collections)
    assert 0 < fills[0].get_alpha() < fills[1].get_alpha() < 1

    text = ax.texts[0].get_text()
    assert f'{data["a"].mean():.3f}' in text
    assert f'{data["a"].std(ddof=1):.3f}' in text


def test_hist_show_norm_false_draws_only_histogram(data):
    """show_norm=False: ни кривой, ни заливок, ни подписи."""
    VisualiserBigData(data).hist(['a'], shared_ax='X', bins=20,
                                 show_norm=False)

    ax = plt.gca()
    assert _norm_curves(ax) == []
    assert list(ax.collections) == []
    assert len(ax.texts) == 0
    assert len(ax.patches) == 20


def test_hist_shared_x_uses_single_axes(data):
    """shared_ax='X': все гистограммы на одной оси."""
    VisualiserBigData(data).hist(['a', 'b'], shared_ax='X', bins=10,
                                 show_norm=False)

    fig = plt.gcf()
    assert len(fig.axes) == 1
    assert len(fig.axes[0].patches) == 20


def test_hist_same_scale_equalizes_limits(data):
    """same_scale=True: одинаковые пределы X и Y на всех подграфиках."""
    VisualiserBigData(data).hist(['a', 'b'], shared_ax='Y', bins=20,
                                 same_scale=True, show_norm=False)

    axes = plt.gcf().axes
    assert len(axes) == 2
    assert axes[0].get_xlim() == axes[1].get_xlim()
    assert axes[0].get_ylim() == axes[1].get_ylim()


def test_hist_curve_matches_histogram_edges(data):
    """Кривая строится по тем же рёбрам бинов, что и столбцы."""
    values = data['a'].to_numpy(dtype=float)
    expected = np.histogram_bin_edges(values, bins=17)[[0, -1]]

    VisualiserBigData(data).hist(['a'], shared_ax='X', bins=17,
                                 show_norm=True)

    x = _norm_curves(plt.gca())[0].get_xdata()
    assert x[0] == pytest.approx(expected[0])
    assert x[-1] == pytest.approx(expected[1])


def test_hist_curve_respects_range(data):
    """Явный range передаётся в рёбра бинов кривой."""
    VisualiserBigData(data).hist(['a'], shared_ax='X', bins=8,
                                 range=(-2, 2), show_norm=True)

    x = _norm_curves(plt.gca())[0].get_xdata()
    assert x[0] == pytest.approx(-2)
    assert x[-1] == pytest.approx(2)


def test_hist_uses_hist_style(data):
    """set_hist_style() влияет на число бинов."""
    v = VisualiserBigData(data)
    v.set_hist_style(bins=7)
    v.hist(['a'], shared_ax='X', show_norm=False)
    assert len(plt.gca().patches) == 7


def test_hist_quantile_default_keeps_all(data):
    """q по умолчанию (1) не отбрасывает данные."""
    VisualiserBigData(data).hist(['a'], shared_ax='X', bins=20,
                                 show_norm=False)
    total = sum(patch.get_height() for patch in plt.gca().patches)
    assert total == pytest.approx(len(data['a']))


def test_hist_quantile_trims_both_tails(data):
    """q=0.8: остаются центральные 80% данных."""
    values = data['a'].to_numpy(dtype=float)
    lo, hi = np.quantile(values, [0.1, 0.9])
    clipped = values[(values >= lo) & (values <= hi)]

    VisualiserBigData(data).hist(['a'], shared_ax='X', bins=50, q=0.8,
                                 show_norm=False)

    ax = plt.gca()
    total = sum(patch.get_height() for patch in ax.patches)
    assert total == pytest.approx(0.8 * len(values), abs=1)
    left = min(patch.get_x() for patch in ax.patches)
    right = max(patch.get_x() + patch.get_width() for patch in ax.patches)
    assert left == pytest.approx(clipped.min())
    assert right == pytest.approx(clipped.max())


def test_hist_quantile_per_column(data):
    """Для каждой колонки квантильные границы считаются отдельно."""
    VisualiserBigData(data).hist(['a', 'b'], shared_ax='Y', bins=30,
                                 q=0.8, show_norm=False)

    for ax, col in zip(plt.gcf().axes, ['a', 'b']):
        values = data[col].to_numpy(dtype=float)
        lo, hi = np.quantile(values, [0.1, 0.9])
        clipped = values[(values >= lo) & (values <= hi)]
        left = min(patch.get_x() for patch in ax.patches)
        right = max(patch.get_x() + patch.get_width() for patch in ax.patches)
        assert left == pytest.approx(clipped.min())
        assert right == pytest.approx(clipped.max())


def test_hist_quantile_show_norm_uses_clipped_values(data):
    """Параметры нормального закона считаются по отфильтрованным данным."""
    values = data['a'].to_numpy(dtype=float)
    lo, hi = np.quantile(values, [0.1, 0.9])
    clipped = values[(values >= lo) & (values <= hi)]

    VisualiserBigData(data).hist(['a'], shared_ax='X', bins=20, q=0.8,
                                 show_norm=True)

    text = plt.gca().texts[0].get_text()
    assert f'$N$ = {len(clipped)}' in text
    assert f'{clipped.mean():.3f}' in text
    assert f'{clipped.std(ddof=1):.3f}' in text


@pytest.mark.parametrize('q', [0, -0.1, 1.1])
def test_hist_quantile_invalid(data, q):
    """q вне диапазона (0, 1] — ошибка."""
    with pytest.raises(ValueError):
        VisualiserBigData(data).hist(['a'], q=q)


def test_plot_x_mode_single_x_labels_by_y(data):
    """shared_ax='X', одна X: подписи берутся из колонок Y."""
    VisualiserBigData(data).plot(['a'], ['b', 'c'], shared_ax='X')

    axes = plt.gcf().axes
    assert [ax.get_lines()[0].get_label() for ax in axes] == ['b', 'c']


def test_plot_x_mode_single_x_custom_labels(data):
    """Пользовательские подписи в режиме 'X' относятся к колонкам Y."""
    VisualiserBigData(data).plot(['a'], ['b', 'c'], labels=['B', 'C'],
                                 shared_ax='X')

    axes = plt.gcf().axes
    assert [ax.get_lines()[0].get_label() for ax in axes] == ['B', 'C']


def test_plot_x_mode_multiple_x_labels_by_x(data):
    """shared_ax='X', несколько X: подписи берутся из колонок X."""
    VisualiserBigData(data).plot(['a', 'b'], ['c'], shared_ax='X')

    ax = plt.gca()
    assert [line.get_label() for line in ax.get_lines()] == ['a', 'b']


def test_plot_y_mode_labels_by_y(data):
    """shared_ax='Y': подписи по-прежнему берутся из колонок Y."""
    VisualiserBigData(data).plot(['a', 'b'], ['c'], shared_ax='Y')

    axes = plt.gcf().axes
    assert [ax.get_lines()[0].get_label() for ax in axes] == ['c', 'c']


def test_plot_by_group_draws_groups_and_missing(data):
    """Каждая группа — своя кривая; строки с NaN в gr_col — серые точки."""
    df = data.copy()
    df.loc[df.index[:5], 'g'] = np.nan

    VisualiserBigData(df).plot_by_group(['a', 'b'], 'c', 'g')

    axes = plt.gcf().axes
    assert len(axes) == 2
    for ax in axes:
        assert set(line.get_label() for line in ax.get_lines()) == {'g1', 'g2'}
        colors = [tuple(line.get_color()) for line in ax.get_lines()]
        assert colors[0] != colors[1]
        assert len(ax.collections) == 1


def test_scatter_colored_adds_colorbar(data):
    """scatter_colored создаёт ось графика и ось colorbar."""
    VisualiserBigData(data).scatter_colored(['a'], 'b', 'c')

    assert len(plt.gcf().axes) == 2


def test_scatter_colored_empty_x_cols_is_noop(data):
    """Пустой x_cols не должен падать на plt.colorbar(None)."""
    VisualiserBigData(data).scatter_colored([], 'a', 'b')

    assert len(plt.gcf().axes) == 0


def test_plot_box_draws_boxes_per_group():
    """Каждая группа — отдельная коробочка, значения идут по Y."""
    df = pd.DataFrame({
        'g': ['b', 'b', 'b', 'a', 'a', 'a'],
        'v': [10.0, 11.0, 12.0, 1.0, 2.0, 3.0],
    })

    ax = VisualiserBigData(df).plot_box('g', 'v', patch_artist=True)

    assert isinstance(ax, Axes)
    assert [label.get_text() for label in ax.get_xticklabels()] == ['b', 'a']
    assert len(ax.patches) == 2
    first, second = ax.patches
    assert first.get_path().vertices[:, 1].min() == pytest.approx(10.5)
    assert first.get_path().vertices[:, 1].max() == pytest.approx(11.5)
    assert second.get_path().vertices[:, 1].min() == pytest.approx(1.5)
    assert second.get_path().vertices[:, 1].max() == pytest.approx(2.5)


def test_plot_box_multiple_columns_creates_subplots(data):
    """Список колонок — отдельный подграфик на каждую в одной фигуре."""
    axes = VisualiserBigData(data).plot_box('g', ['a', 'b'])

    assert isinstance(axes, np.ndarray)
    assert len(axes) == 2
    assert len(plt.gcf().axes) == 2
    for ax in axes:
        assert [label.get_text() for label in ax.get_xticklabels()] == [
            'g1', 'g2'
        ]


def test_plot_box_sets_axis_names_for_decorate(data):
    """plot_box() обновляет подписи осей для decorate()."""
    v = VisualiserBigData(data)
    v.plot_box('g', ['a', 'b'])
    v.decorate(show=False)

    axes = plt.gcf().axes
    assert [ax.get_xlabel() for ax in axes] == ['g', 'g']
    assert [ax.get_ylabel() for ax in axes] == ['a', 'b']


def test_plot_box_skips_missing_groups():
    """Строки с NaN в колонке группировки не образуют коробочку."""
    df = pd.DataFrame({
        'g': ['b', np.nan, 'a', 'b', 'a'],
        'v': [1.0, 99.0, 2.0, 3.0, 4.0],
    })

    ax = VisualiserBigData(df).plot_box('g', 'v', patch_artist=True)

    assert [label.get_text() for label in ax.get_xticklabels()] == ['b', 'a']
    assert ax.patches[0].get_path().vertices[:, 1].max() == pytest.approx(2.5)


def test_plot_box_missing_column_raises(data):
    """Отсутствующая колонка — понятный KeyError."""
    with pytest.raises(KeyError, match='отсутствуют'):
        VisualiserBigData(data).plot_box('g', 'nope')


def test_plot_box_empty_cols_is_noop(data):
    """Пустой список колонок не создаёт осей."""
    axes = VisualiserBigData(data).plot_box('g', [])

    assert len(axes) == 0
    assert len(plt.gcf().axes) == 0


def test_plot_box_uses_provided_axes(data):
    """Переданные оси используются и возвращаются."""
    _, axes = plt.subplots(1, 2)

    result = VisualiserBigData(data).plot_box('g', ['a', 'b'], ax=axes)

    assert list(result) == list(axes)


def test_plot_box_one_axis_for_multiple_columns_raises(data):
    """Одна ось на несколько колонок — понятная ошибка."""
    _, ax = plt.subplots()

    with pytest.raises(ValueError, match='несколько осей'):
        VisualiserBigData(data).plot_box('g', ['a', 'b'], ax=ax)


def test_decorate_saves_file(data, tmp_path):
    """decorate(file_name=...) сохраняет непустой файл."""
    out = tmp_path / 'hist.png'

    v = VisualiserBigData(data)
    v.hist(['a'], bins=10)
    v.decorate(file_name=str(out), show=False)

    assert out.exists()
    assert out.stat().st_size > 0


def test_init_reads_csv_path(tmp_path):
    """Путь к CSV можно передать прямо в конструктор."""
    df = pd.DataFrame({'x': [1, 2, 3], 'y': [0.5, 1.5, 2.5]})
    path = tmp_path / 'data.csv'
    df.to_csv(path, sep=';', index=False)

    v = VisualiserBigData(path)

    pd.testing.assert_frame_equal(v.data, df)


def test_read_csv_reads_file(tmp_path):
    """read_csv создаёт визуализатор и определяет разделитель сам."""
    df = pd.DataFrame({'x': [1, 2], 'y': [3, 4]})
    path = tmp_path / 'data.csv'
    df.to_csv(path, index=False)

    v = VisualiserBigData.read_csv(path)

    assert isinstance(v, VisualiserBigData)
    pd.testing.assert_frame_equal(v.data, df)


def test_read_csv_passes_kwargs(tmp_path):
    """read_csv пробрасывает параметры в pd.read_csv."""
    df = pd.DataFrame({'x': [1, 2], 'y': [3, 4]})
    path = tmp_path / 'data.csv'
    df.to_csv(path, sep=';', index=False)

    v = VisualiserBigData.read_csv(path, sep=';', usecols=['y'])

    pd.testing.assert_frame_equal(v.data, df[['y']])


def test_init_dataframe_with_read_csv_kwargs_raises(data):
    """Параметры pd.read_csv нельзя передавать вместе с DataFrame."""
    with pytest.raises(TypeError):
        VisualiserBigData(data, sep=';')


def test_init_invalid_type_raises():
    """Неподдерживаемый тип данных вызывает TypeError."""
    with pytest.raises(TypeError):
        VisualiserBigData(42)


def test_read_csv_with_delimiter(tmp_path):
    """Явный delimiter не конфликтует с автоопределением разделителя."""
    path = tmp_path / 'data.csv'
    path.write_text('a;b\n1;2\n', encoding='utf-8')

    v = VisualiserBigData.read_csv(path, delimiter=';')

    assert v.data.columns.tolist() == ['a', 'b']


def test_plot_more_than_four_columns(data):
    """Для 5+ колонок раскладка строится динамически."""
    df = pd.DataFrame({f'x{i}': data['a'] for i in range(6)})

    VisualiserBigData(df).plot(
        [f'x{i}' for i in range(6)], ['x0'], shared_ax='Y'
    )

    assert len(plt.gcf().axes) == 6


def test_plot_by_group_rejects_empty_colors(data):
    """Пустой список цветов — понятная ошибка."""
    with pytest.raises(ValueError, match='colors'):
        VisualiserBigData(data).plot_by_group('a', 'b', 'g', colors=[])


def test_hist_sets_axis_names(data):
    """hist() обновляет подписи осей для decorate()."""
    v = VisualiserBigData(data)
    v.hist(['a'], shared_ax='X', show_norm=False)
    v.decorate(show=False, close=False)

    ax = plt.gca()
    assert ax.get_xlabel() == 'Значение'
    assert ax.get_ylabel() == 'Количество'


def test_decorate_keeps_existing_suptitle(data):
    """decorate() без title не стирает заголовок фигуры."""
    v = VisualiserBigData(data)
    v.plot('a', 'b')
    plt.gcf().suptitle('Ручной заголовок')

    v.decorate(show=False, close=False)

    assert plt.gcf()._suptitle.get_text() == 'Ручной заголовок'


def test_plot_returns_single_axes(data):
    """Один подграфик возвращается как Axes, как plt.subplots(1, 1)."""
    result = VisualiserBigData(data).plot('a', 'b')

    assert isinstance(result, Axes)
    assert result is plt.gca()


def test_plot_returns_ndarray_for_multiple_axes(data):
    """Несколько подграфиков возвращаются как ndarray осей."""
    result = VisualiserBigData(data).plot(
        ['a', 'b'], ['c'], shared_ax='Y'
    )

    assert isinstance(result, np.ndarray)
    assert result.ndim == 1
    assert result.tolist() == plt.gcf().axes


def test_plot_returns_passed_axes(data):
    """Переданная ось возвращается тем же объектом."""
    _, ax = plt.subplots()

    result = VisualiserBigData(data).plot('a', 'b', ax=ax)

    assert result is ax


def test_plot_by_group_returns_axes(data):
    """plot_by_group возвращает одну ось или ndarray осей."""
    one = VisualiserBigData(data).plot_by_group('a', 'b', 'g')
    assert isinstance(one, Axes)

    plt.close('all')
    many = VisualiserBigData(data).plot_by_group(['a', 'b'], 'c', 'g')
    assert isinstance(many, np.ndarray)
    assert len(many) == 2


def test_hist_returns_axes(data):
    """hist возвращает Axes при shared_ax='X' и ndarray при 'Y'."""
    one = VisualiserBigData(data).hist(
        ['a', 'b'], shared_ax='X', show_norm=False
    )
    assert isinstance(one, Axes)

    plt.close('all')
    many = VisualiserBigData(data).hist(
        ['a', 'b'], shared_ax='Y', show_norm=False
    )
    assert isinstance(many, np.ndarray)
    assert len(many) == 2


def test_plothist_returns_plot_and_hist_axes(data):
    """plothist возвращает [ось графика, ось гистограммы]."""
    result = VisualiserBigData(data).plothist('a', 'b')

    assert isinstance(result, np.ndarray)
    assert len(result) == 2
    assert result[0] is plt.gcf().axes[0]
    assert len(result[1].patches) > 0


def test_scatter_colored_returns_plot_axes_without_colorbar(data):
    """scatter_colored возвращает только оси графиков."""
    result = VisualiserBigData(data).scatter_colored(['a'], 'b', 'c')

    assert isinstance(result, Axes)
    assert result is plt.gcf().axes[0]
    assert len(plt.gcf().axes) == 2


def test_decorate_returns_axes(data):
    """decorate возвращает оформленные оси."""
    v = VisualiserBigData(data)
    v.plot('a', 'b')

    result = v.decorate(show=False)

    assert isinstance(result, Axes)
    assert result is plt.gca()
