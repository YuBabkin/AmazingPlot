"""Тесты set_style() и set_cycle() из amazing_plot.amazing_style."""

import matplotlib

matplotlib.use('Agg')

import matplotlib.pyplot as plt
import pytest
from cycler import cycler

from amazing_plot import set_cycle, set_style
from amazing_plot.amazing_style import (
    ALL_PALETTES,
    ALL_THEMES,
    colors_blue,
    colors_neon,
    colors_red,
)


@pytest.fixture(autouse=True)
def _restore_rcparams():
    """Сохранить и восстановить rcParams вокруг теста."""
    saved = dict(plt.rcParams)
    plt.close('all')
    yield
    plt.rcParams.update(saved)
    plt.close('all')


def _cycle_colors():
    return [step['color'] for step in plt.rcParams['axes.prop_cycle']]


def test_set_style_applies_theme():
    """set_style() применяет параметры выбранной темы."""
    set_style('mars')

    theme = ALL_THEMES['mars']
    assert plt.rcParams['axes.facecolor'] == theme['axes.facecolor']
    assert plt.rcParams['axes.labelcolor'] == theme['axes.labelcolor']
    assert plt.rcParams['grid.alpha'] == theme['grid.alpha']


@pytest.mark.parametrize('theme', ['white', 'aqua', 'mars', 'dark_space',
                                   'contrast', 'vacuum'])
def test_set_style_all_themes(theme):
    """Каждая тема из ALL_THEMES устанавливается без ошибок."""
    set_style(theme)
    assert plt.rcParams['axes.facecolor'] == ALL_THEMES[theme]['axes.facecolor']


def test_set_style_unknown_theme_raises():
    """Неизвестная тема — ошибка."""
    with pytest.raises(ValueError, match="Тема 'unknown' не найдена"):
        set_style('unknown')


def test_set_style_rejects_color_list():
    """Список цветов больше не принимается: для него есть set_cycle()."""
    with pytest.raises(TypeError, match='set_cycle'):
        set_style(['red', 'blue'])


def test_set_style_rejects_non_string():
    """Не строка — ошибка с понятным сообщением."""
    with pytest.raises(TypeError):
        set_style(42)


def test_set_cycle_predefined_palettes():
    """Готовые палитры из файла ставятся по имени."""
    for name, expected in ALL_PALETTES.items():
        set_cycle(name)
        assert _cycle_colors() == expected


def test_set_cycle_unknown_palette_raises():
    """Неизвестная палитра — ошибка."""
    with pytest.raises(ValueError, match="Палитра 'unknown' не найдена"):
        set_cycle('unknown')


def test_set_cycle_colors_list():
    """Произвольный список цветов."""
    set_cycle(['red', 'blue', '#00FF00'])
    assert _cycle_colors() == ['red', 'blue', '#00FF00']


def test_set_cycle_predefined_colors_constant():
    """Константы colors_* — обычные списки цветов."""
    set_cycle(colors_red)
    assert _cycle_colors() == colors_red

    set_cycle(colors_blue)
    assert _cycle_colors() == colors_blue


def test_set_cycle_style_dicts():
    """Список словарей стилей задаёт стили шагов цикла."""
    set_cycle([
        {'color': 'red', 'marker': '+', 'linestyle': '-'},
        {'color': 'blue', 'marker': 'o', 'linestyle': '--'},
    ])

    steps = list(plt.rcParams['axes.prop_cycle'])
    assert [s['color'] for s in steps] == ['red', 'blue']
    assert [s['marker'] for s in steps] == ['+', 'o']
    assert [s['linestyle'] for s in steps] == ['-', '--']


def test_set_cycle_style_dicts_expand_lists():
    """Списки внутри словаря разворачиваются в несколько шагов."""
    set_cycle([
        {'color': ['red', 'blue'], 'marker': ['+', 'o']},
    ])

    steps = list(plt.rcParams['axes.prop_cycle'])
    assert len(steps) == 4
    assert [s['color'] for s in steps] == ['red', 'red', 'blue', 'blue']


def test_set_cycle_style_dicts_scalar_values():
    """Скалярные значения в словаре стилей тоже допустимы."""
    set_cycle([
        {'color': 'red', 'markersize': 8, 'alpha': 0.5},
        {'color': 'blue', 'markersize': 4, 'alpha': 0.9},
    ])

    steps = list(plt.rcParams['axes.prop_cycle'])
    assert [s['markersize'] for s in steps] == [8, 4]
    assert [s['alpha'] for s in steps] == [0.5, 0.9]


def test_set_cycle_style_dicts_different_keys_raise():
    """У всех словарей стилей должен быть один набор ключей."""
    with pytest.raises(ValueError, match='одинаковый набор ключей'):
        set_cycle([{'color': 'red'}, {'marker': 'o'}])


def test_set_cycle_empty_style_dict_raises():
    """Пустой словарь стилей — понятная ошибка."""
    with pytest.raises(ValueError, match='Словари стилей'):
        set_cycle([{}])


def test_set_cycle_empty_list_raises():
    """Пустой список цветов — ошибка."""
    with pytest.raises(ValueError, match='не может быть пустым'):
        set_cycle([])


def test_set_cycle_accepts_cycler():
    """Готовый Cycler устанавливается как есть."""
    expected = cycler('color', colors_neon)
    set_cycle(expected)
    assert _cycle_colors() == colors_neon


def test_set_cycle_rejects_wrong_type():
    """Неподдерживаемый тип — ошибка."""
    with pytest.raises(TypeError, match='названием палитры'):
        set_cycle(42)


def test_theme_and_cycle_work_together():
    """Тема и цикл применяются независимо друг от друга."""
    set_style('aqua')
    set_cycle('neon')

    plt.plot([0, 1], [0, 1])
    plt.plot([0, 1], [1, 0])

    colors = [line.get_color() for line in plt.gca().get_lines()]
    assert colors == colors_neon[:2]
    assert plt.rcParams['axes.facecolor'] == ALL_THEMES['aqua']['axes.facecolor']
