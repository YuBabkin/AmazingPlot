"""
Примеры использования библиотеки amazing_plot.

Запуск: python3 -m example.demo

Результаты сохраняются в папку img/.
"""

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from amazing_plot import *

IMG_DIR = 'img'
os.makedirs(IMG_DIR, exist_ok=True)


# ──────────────────────────────────────────────
# 1. Темы оформления
# ──────────────────────────────────────────────

def demo_themes():
    """Демонстрация всех доступных тем — каждая тема в отдельном файле."""
    x = np.linspace(0, 10, 100)

    for theme in ['white', 'aqua', 'mars', 'dark_space', 'contrast', 'vacuum']:
        set_style(theme)
        plt.figure(figsize=(10, 6))

        for i in range(1, 5):
            plt.plot(x, np.sin(x * i) + i * 0.3, label=f'sin({i}x)',
                     marker='', linewidth=1.5)
        plt.title(f'Тема: {theme}', fontsize=13)
        plt.legend(fontsize=10)

        plt.savefig(f'{IMG_DIR}/demo_theme_{theme}.png', dpi=100)
        plt.close()
        print(f'  ✓ {IMG_DIR}/demo_theme_{theme}.png')


# ──────────────────────────────────────────────
# 2. VisualiserBigData
# ──────────────────────────────────────────────

def demo_visualiser_overlay():
    """VisualiserBigData.plot(shared_ax='Y') — кривые на одной оси."""
    data = pd.DataFrame({
        'x1': np.linspace(0, 10, 50),
        'x2': np.linspace(0, 10, 50) ** 1.2,
        'y1': np.random.randn(50).cumsum(),
        'y2': np.sin(np.linspace(0, 10, 50)) * 5,
    })

    set_style('white')
    plt.rcParams['figure.figsize'] = [10, 6]

    v = VisualiserBigData(data)
    v.set_style(markersize=5, alpha=0.7)
    v.plot('x1', ['y1', 'y2'], labels=['Случайное блуждание', 'Синус'],
                shared_ax='Y')
    v.decorate(title='Несколько кривых на одном графике', show=False)
    plt.savefig(f'{IMG_DIR}/demo_visualiser_overlay.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_visualiser_overlay.png')


def demo_visualiser_multiplot():
    """VisualiserBigData.plot — несколько подграфиков."""
    data = pd.DataFrame({
        'x1': np.linspace(0, 10, 50),
        'x2': np.linspace(0, 5, 50),
        'y': np.sin(np.linspace(0, 10, 50)),
    })

    set_style('aqua')
    v = VisualiserBigData(data)
    v.set_style(linestyle='None', marker='o', markersize=6, alpha=0.6)
    v.plot(['x1', 'x2'], ['y'], shared_ax='Y')
    v.decorate(x_labels=['по x1', 'по x2'],
               title='Множественные подграфики', show=False)
    plt.savefig(f'{IMG_DIR}/demo_visualiser_multiplot.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_visualiser_multiplot.png')


def demo_visualiser_by_group():
    """VisualiserBigData.plot_by_group — группировка линий."""
    np.random.seed(42)
    data = pd.DataFrame({
        'x': np.tile(np.linspace(0, 5, 20), 3),
        'y': np.random.randn(60).cumsum(),
        'group': np.repeat(['A', 'B', 'C'], 20),
    })

    set_style('mars')
    v = VisualiserBigData(data)
    v.set_style(linestyle='None', marker='+', markersize=8, alpha=0.5)
    v.plot_by_group('x', 'y', 'group')
    v.decorate(legend=True, title='Группировка кривых по категориям',
               show=False)
    plt.savefig(f'{IMG_DIR}/demo_visualiser_by_group.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_visualiser_by_group.png')


def demo_visualiser_hist():
    """VisualiserBigData.hist — гистограммы распределений."""
    np.random.seed(11)
    n = 400
    data = pd.DataFrame({
        'x': np.random.normal(0, 1, n),
        'y': np.random.normal(2, 1.2, n),
        'z': np.random.normal(-1, 0.7, n),
    })

    set_style('aqua')
    v = VisualiserBigData(data)
    v.set_hist_style(bins=25, alpha=0.5)
    v.hist(['x', 'y', 'z'], shared_ax='Y')
    v.decorate(legend=True, title='Сравнение распределений', show=False)
    plt.savefig(f'{IMG_DIR}/demo_visualiser_hist.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_visualiser_hist.png')


def demo_visualiser_colored():
    """VisualiserBigData — раскраска по значениям."""
    np.random.seed(7)
    n = 100
    data = pd.DataFrame({
        'x': np.random.randn(n).cumsum(),
        'y': np.random.randn(n).cumsum(),
        'z': np.random.rand(n) * 10,
        'cat': np.random.choice(['Низкий', 'Средний', 'Высокий'], n),
    })

    set_style('dark_space')
    v = VisualiserBigData(data)
    v.set_style(linestyle='None', marker='o', markersize=6, alpha=0.7)

    v.plot_by_group('x', 'y', gr_col='cat',
                    colors=['red', 'green', 'blue'])
    decorate_plot(title='Дискретная раскраска по категориям', show=False)
    plt.savefig(f'{IMG_DIR}/demo_discrete_colored.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_discrete_colored.png')

    v.scatter_colored('x', 'y', 'z')
    decorate_plot(title='Точечный график с раскраской', show=False)
    plt.savefig(f'{IMG_DIR}/demo_scatter_colored.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_scatter_colored.png')


# ──────────────────────────────────────────────
# 3. Standalone-функции
# ──────────────────────────────────────────────

def demo_standalone():
    """plot_df, plot_dual, plot_with_group, plot_with_start_label."""
    df = pd.DataFrame({
        'time': pd.date_range('2025-06-01', periods=8, freq='30min'),
        'x': np.linspace(1, 8, 8),
        'y1': [2.1, 2.5, 3.0, 2.8, 3.2, 3.5, 3.3, 3.8],
        'y2': [5.0, 4.7, 4.9, 5.2, 5.1, 4.8, 5.3, 5.0],
        'cat': ['A', 'A', 'B', 'B', 'A', 'B', 'A', 'B'],
    })

    set_style('white')
    plt.rcParams['figure.figsize'] = [10, 6]

    plot_df(df, 'x', 'y1')
    decorate_plot(title='Простой график', show=False)
    plt.savefig(f'{IMG_DIR}/demo_standalone_plot_df.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_standalone_plot_df.png')

    plot_dual(df, 'x', 'y1', 'y2', title='График с двойной осью Y',
              show=False)
    plt.savefig(f'{IMG_DIR}/demo_standalone_plot_dual.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_standalone_plot_dual.png')

    plot_with_group(df, 'x', 'y1', 'cat')
    decorate_plot(title='Разделение кривых по группам', show=False)
    plt.savefig(f'{IMG_DIR}/demo_standalone_plot_with_group.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_standalone_plot_with_group.png')

    plot_with_start_label(df, 'x', 'y1')
    decorate_plot(title='Подпись первой точки на графике',
                  show=False)
    plt.savefig(f'{IMG_DIR}/demo_standalone_start_label.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_standalone_start_label.png')


def demo_standalone_multiplot():
    """multiplot_by_group (standalone) и set_limits."""
    data = pd.DataFrame({
        'x1': np.linspace(0, 5, 10),
        'x2': np.linspace(0, 5, 10) ** 1.5,
        'y': np.random.randn(10).cumsum(),
        'g': ['A', 'A', 'B', 'B', 'A', 'B', 'A', 'B', 'A', 'B'],
    })

    set_style('contrast')
    multiplot_by_group(data, ['x1', 'x2'], 'y', 'g', share=True)
    decorate_plot(title='Множественные подграфики с группировкой', show=False)
    plt.savefig(f'{IMG_DIR}/demo_standalone_multiplot_group.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_standalone_multiplot_group.png')


# ──────────────────────────────────────────────
# 4. Эффект свечения
# ──────────────────────────────────────────────

def demo_glow():
    """pplot, pscatter — эффект неонового свечения."""
    x = np.linspace(0, 4 * np.pi, 40)

    set_style('dark_space')
    plt.rcParams['figure.figsize'] = [10, 6]

    with use_amazing_plot():
        for i in range(3):
            plt.plot(x, np.sin(x + i * 1.2) + i,
                     label=f'Канал {i + 1}', marker='+', markersize=6)
        plt.title('Эффект неонового свечения')
        plt.legend()
        plt.savefig(f'{IMG_DIR}/demo_glow_context.png', dpi=100)
        plt.close()
    print(f'  ✓ {IMG_DIR}/demo_glow_context.png')

    set_style('vacuum')
    patcher = AmazingPatcher()
    patcher.apply()
    plt.plot(x, np.sin(x), '+', label='sin', markersize=6)
    plt.plot(x, np.cos(x), '.', label='cos', markersize=6)
    plt.title('Эффект свечения через AmazingPatcher')
    plt.legend()
    plt.savefig(f'{IMG_DIR}/demo_glow_patcher.png', dpi=100)
    patcher.restore()
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_glow_patcher.png')


# ──────────────────────────────────────────────
# 5. Сложный пример: все эффекты вместе
# ──────────────────────────────────────────────

def demo_visualiser_bigdata():
    """Комплексный пример — загрузка сгенерированных данных."""
    csv_path = 'data/example_data.csv'
    if not os.path.exists(csv_path):
        print('  ⚠ data/example_data.csv не найден. Сначала запусти:')
        print('     python3 -m example.generate_data')
        return

    data = pd.read_csv(csv_path, sep=';')

    set_style('white')
    plt.rcParams['figure.figsize'] = [12, 8]

    v = VisualiserBigData(data)
    v.set_style(markersize=4, alpha=0.5)

    cols_x = ['r', 'epsilon', 'theta', 'r1']
    cols_y = ['dR', 'dEpsilon', 'dTheta', 'dR1']
    labels_y = [r'$\Delta R$', r'$\Delta\varepsilon$',
                r'$\Delta\theta$', r'$\Delta\dot R$']

    v.plot(cols_x, cols_y, labels=labels_y, shared_ax='Y')
    v.decorate(
        x_labels=[r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$'],
        y_labels=labels_y,
        legend=True,
        title=r'Ошибки измерений $\Delta X (R, \varepsilon, \theta)$',
        show=False,
    )
    plt.savefig(f'{IMG_DIR}/demo_bigdata_multiplot.png', dpi=100)
    plt.close()
    print(f'  ✓ {IMG_DIR}/demo_bigdata_multiplot.png')


# ──────────────────────────────────────────────

if __name__ == '__main__':
    print('Запуск примеров amazing_plot...\n')

    demo_themes()
    demo_visualiser_overlay()
    demo_visualiser_multiplot()
    demo_visualiser_by_group()
    demo_visualiser_hist()
    demo_visualiser_colored()
    demo_standalone()
    demo_standalone_multiplot()
    demo_glow()
    demo_visualiser_bigdata()

    print(f'\nГотово. Все изображения сохранены в {IMG_DIR}/')
