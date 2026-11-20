"""
Примеры использования библиотеки amazing_plot.

Запуск: python3 -m example.demo

Результаты сохраняются в папку img/.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from amazing_plot import (
    AmazingPatcher,
    VisualiserBigData,
    decorate_plot,
    multiplot_by_group,
    plot_df,
    plot_dual,
    plot_with_group,
    plot_with_start_label,
    set_style,
    use_amazing_plot,
)

ROOT_DIR = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT_DIR / 'img'
IMG_DIR.mkdir(parents=True, exist_ok=True)

DATA_PATH = ROOT_DIR / 'data' / 'example_data.csv'
data = VisualiserBigData.read_csv(DATA_PATH).data

FIG_SIZE = [8, 5]


# ──────────────────────────────────────────────
# 1. Темы оформления
# ──────────────────────────────────────────────

def demo_themes():
    """Демонстрация всех доступных тем — каждая тема в отдельном файле."""
    v = VisualiserBigData(data)

    x_cols = ['r']
    x_tex = [r'$R$']
    y_cols1 = ['r', 'epsilon', 'theta']
    y_cols2 = ['r_trend', 'epsilon_trend', 'theta_trend']
    y_tex1 = [r'$r$', r'$\varepsilon$', r'$\theta$']
    y_tex2 = [r'$r_{trend}$', r'$\varepsilon_{trend}$', r'$\theta_{trend}$']

    for theme in ['white', 'aqua', 'mars', 'dark_space', 'contrast', 'vacuum']:
        set_style(theme)
        plt.figure(figsize=FIG_SIZE)

        v.set_style(linestyle='none', marker='+')
        v.plot(x_cols, y_cols1,
               labels=y_tex1,
               shared_ax='Y')

        v.set_style(linestyle='-', marker=None)
        v.plot(x_cols, y_cols2,
               labels=y_tex2,
               shared_ax='Y')

        v.decorate(x_tex, y_tex1+y_tex2, legend=True,
                   title=f'Тема: {theme}',
                   file_name=f'{IMG_DIR}/demo_theme_{theme}.png',
                   close=True)

        print(f'  ✓ {IMG_DIR}/demo_theme_{theme}.png')

# ──────────────────────────────────────────────
# 2. VisualiserBigData
# ──────────────────────────────────────────────

def demo_visualiser_overlay():
    """VisualiserBigData.plot(shared_ax='Y') — кривые на одной оси."""
    set_style('white')
    plt.figure(figsize=FIG_SIZE)

    v = VisualiserBigData(data)
    v.set_style(markersize=5, alpha=0.7)
    v.plot('r', ['dR', 'dEpsilon'], labels=[r'$\Delta R$', r'$\Delta \varepsilon$'],
                shared_ax='Y')
    v.decorate(title='Несколько данных на одном графике', show=False,
               file_name=f'{IMG_DIR}/demo_visualiser_overlay.png', close=True)

    print(f'  ✓ {IMG_DIR}/demo_visualiser_overlay.png')


def demo_visualiser_multiplot():
    """VisualiserBigData.plot — несколько подграфиков."""
    x_cols = ['r', 'epsilon', 'theta', 'r1']
    x_tex = [r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$']
    y_cols = ['dR', 'dEpsilon', 'dTheta', 'dR1']
    y_tex = [r'$\Delta R$', r'$\Delta\varepsilon$', r'$\Delta\theta$', r'$\Delta\dot R$']

    set_style('mars')
    plt.figure(figsize=FIG_SIZE)
    v = VisualiserBigData(data)
    v.set_style(linestyle='None', marker='.', markersize=6, alpha=0.4)
    v.plot(x_cols, y_cols, labels=y_tex, shared_ax='Y')
    v.decorate(x_labels=x_tex,
               y_labels=y_tex,
               legend=True,
               title=r'Ошибки измерения', show=False,
               file_name=f'{IMG_DIR}/demo_visualiser_multiplot.png', close=True)

    print(f'  ✓ {IMG_DIR}/demo_visualiser_multiplot.png')


def demo_visualiser_by_group():
    """VisualiserBigData.plot_by_group() — группировка линий."""
    x_cols = ['r', 'epsilon', 'theta', 'r1']
    x_tex = [r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$']
    y_cols = ['dR']
    y_tex = [r'$\Delta R$']

    set_style('dark_space')
    plt.figure(figsize=FIG_SIZE)
    v = VisualiserBigData(data)
    v.set_style(linestyle='None', marker='+', markersize=8, alpha=0.5)
    v.plot_by_group(x_cols, y_cols,
                    gr_col='group',
                    colors=['red', 'green', 'blue'])
    v.decorate(x_tex, y_tex,
               legend=True,
               title='Группировка кривых по категориям (plot_by_group)',
               file_name=f'{IMG_DIR}/demo_visualiser_by_group.png',
               show=False, close=True)

    print(f'  ✓ {IMG_DIR}/demo_visualiser_by_group.png')


def demo_visualiser_colored():
    """VisualiserBigData — раскраска по значениям."""
    x_cols = ['r', 'epsilon', 'theta', 'r1']
    x_tex = [r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$']
    y_cols = 'dR'
    y_tex = [r'$\Delta R$']

    set_style('dark_space')
    plt.figure(figsize=FIG_SIZE)

    v = VisualiserBigData(data)

    v.scatter_colored(x_cols, y_cols, colored_col='r1')
    v.decorate(x_tex, y_tex, legend=True,
               title='Функция scatter_colored',
               file_name=f'{IMG_DIR}/demo_scatter_colored.png',
               show=False, close=True)

    print(f'  ✓ {IMG_DIR}/demo_scatter_colored.png')


def demo_visualiser_box():
    """VisualiserBigData.plot_box — коробчатые диаграммы по группам."""
    set_style('mars')
    plt.figure(figsize=(10, 8))

    v = VisualiserBigData(data)
    v.plot_box('group', ['dR', 'dEpsilon', 'dTheta', 'dR1'])
    v.decorate(
        title=['dR', 'dEpsilon', 'dTheta', 'dR1'],
        show=False,
        file_name=f'{IMG_DIR}/demo_visualiser_box.png',
        close=True,
    )

    print(f'  ✓ {IMG_DIR}/demo_visualiser_box.png')


def demo_visualiser_hist():
    """VisualiserBigData.hist — гистограммы распределений."""
    set_style('aqua')
    plt.figure(figsize=FIG_SIZE)
    v = VisualiserBigData(data)

    v.set_hist_style(bins=25, alpha=0.5, edgecolor='black')

    v.hist(['dR', 'dEpsilon', 'dTheta'], shared_ax='X')
    v.decorate(legend=True, title='Сравнение распределений',
               file_name=f'{IMG_DIR}/demo_visualiser_hist_sharedX.png', close=True)

    v.hist(['dR', 'dEpsilon', 'dTheta'], shared_ax='Y', show_norm=True)
    v.decorate(title='Сравнение распределений',
               file_name=f'{IMG_DIR}/demo_visualiser_hist_sharedY.png', close=True)

    v.hist(['dR', 'dTheta'], shared_ax='X', show_norm=True)
    v.decorate(legend=True, title='Гистограммы с наложенным нормальным законом', show=False,
               file_name=f'{IMG_DIR}/demo_visualiser_hist_shared_norm.png', close=True)


    print(f'  ✓ {IMG_DIR}/demo_visualiser_hist.png')


def demo_visualiser_plothist():
    """VisualiserBigData.plothist — график зависимости и гистограмма."""
    set_style('white')
    plt.figure(figsize=FIG_SIZE)

    v = VisualiserBigData(data)
    v.set_style(markersize=5, alpha=0.6)
    v.set_hist_style(bins=30, alpha=0.5)
    v.plothist('r', 'dR')
    v.decorate(title='График зависимости и гистограмма распределения',
               show=False,
               file_name=f'{IMG_DIR}/demo_visualiser_plothist.png',
               close=True)

    print(f'  ✓ {IMG_DIR}/demo_visualiser_plothist.png')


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
    plt.figure(figsize=FIG_SIZE)

    plot_df(df, 'x', 'y1')
    decorate_plot(title='Простой график', show=False,
                  file_name=f'{IMG_DIR}/demo_standalone_plot_df.png', close=True)

    print(f'  ✓ {IMG_DIR}/demo_standalone_plot_df.png')

    plot_dual(df, 'x', 'y1', 'y2', marker = 'o',
              title='График с двойной осью Y',
              show=False)
    decorate_plot(title='График с двойной осью Y',
                  file_name=f'{IMG_DIR}/demo_standalone_plot_dual.png', close=True)

    print(f'  ✓ {IMG_DIR}/demo_standalone_plot_dual.png')

    plot_with_group(df, 'x', 'y1', 'cat')
    decorate_plot(title='Разделение кривых по группам', show=False,
                  file_name=f'{IMG_DIR}/demo_standalone_plot_with_group.png', close=True)

    print(f'  ✓ {IMG_DIR}/demo_standalone_plot_with_group.png')

    plot_with_start_label(df, 'x', 'y1')
    decorate_plot(title='Подпись первой точки на графике',
                  file_name=f'{IMG_DIR}/demo_standalone_start_label.png', close=True)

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
    decorate_plot(title='Множественные подграфики с группировкой', show=False,
                  file_name=f'{IMG_DIR}/demo_standalone_multiplot_group.png', close=True)
    print(f'  ✓ {IMG_DIR}/demo_standalone_multiplot_group.png')


# ──────────────────────────────────────────────
# 4. Эффект свечения
# ──────────────────────────────────────────────

def demo_glow():
    """pplot, pscatter — эффект неонового свечения."""
    x = np.linspace(0, 4 * np.pi, 40)

    set_style('dark_space')
    plt.figure(figsize=FIG_SIZE)

    with use_amazing_plot():
        # всё что внутри конструкции -- всё с эффектом свечения
        for i in range(3):
            plt.plot(x, np.sin(x + i * 1.2) + i,
                     label=f'Канал {i + 1}', marker='+', markersize=6)
        plt.title('Эффект неонового свечения')
        plt.legend()
        decorate_plot(title='Эффект неонового свечения',
                      file_name=f'{IMG_DIR}/demo_glow_context.png', close=True)
    print(f'  ✓ {IMG_DIR}/demo_glow_context.png')

    patcher = AmazingPatcher()
    patcher.apply()
    # начало эффекта свечения
    plt.plot(x, np.sin(x), '-+', label='sin', markersize=6)
    plt.plot(x, np.cos(x), '-', label='cos', markersize=6)
    plt.title('Эффект свечения через AmazingPatcher')
    plt.legend()
    decorate_plot(title='Эффект свечения через AmazingPatcher',
                  file_name=f'{IMG_DIR}/demo_glow_patcher.png', close=True)
    # конец эффекта свечения
    patcher.restore()

    print(f'  ✓ {IMG_DIR}/demo_glow_patcher.png')


# ──────────────────────────────────────────────
# 5. Сложный пример: все эффекты вместе
# ──────────────────────────────────────────────

def demo_visualiser_bigdata():
    """Комплексный пример — загрузка сгенерированных данных."""
    csv_path = ROOT_DIR / 'data' / 'example_data.csv'
    if not csv_path.exists():
        print('  ⚠ data/example_data.csv не найден. Сначала запусти:')
        print('     python3 -m example.generate_data')
        return

    data = VisualiserBigData.read_csv(csv_path).data

    set_style('white')
    plt.figure(figsize=FIG_SIZE)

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
        file_name=f'{IMG_DIR}/demo_bigdata_multiplot.png', close=True,
    )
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
    demo_visualiser_box()
    demo_visualiser_plothist()
    demo_standalone()
    demo_standalone_multiplot()
    demo_glow()
    demo_visualiser_bigdata()

    print(f'\nГотово. Все изображения сохранены в {IMG_DIR}/')
