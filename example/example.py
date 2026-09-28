import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

from amazing_plot import *

FIG_SIZE = [8, 5]


def test_multiplot(data):

    x_cols = ['r', 'epsilon', 'theta', 'r1']
    x_tex = [r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$']
    y_cols = ['dR', 'dEpsilon', 'dTheta', 'dR1']
    y_tex = [r'$\Delta R$', r'$\Delta\varepsilon$', r'$\Delta\theta$', r'$\Delta\dot R$']

    v_ot = VisualiserBigData(data)
    v_ot.set_style(markersize=7, alpha=0.7)

    v_ot.plot(x_cols, y_cols, labels=y_tex, shared_ax='Y')
    v_ot.decorate(x_tex, y_tex, legend=True,
                  title=r'Ошибки измерений $\Delta X (R, \varepsilon, \theta)$',
                  file_name='img/multiplot.png',
                  bbox_inches='tight')

    # for i, y in enumerate(y_cols):
    #     v_ot.plot(x_cols, y, labels=y_tex[i])
    #     v_ot.decorate(x_tex, y_tex[i], title=r'Ошибки измерений $\Delta X (R, \varepsilon, \theta)$')



def test_plot_by_group(data):

    x_cols = ['r', 'epsilon', 'theta', 'r1']
    x_tex = [r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$']
    # y_cols = ['dR', 'dEpsilon', 'dTheta', 'dR1']
    # y_tex = [r'$\Delta R$', r'$\Delta\varepsilon$', r'$\Delta\theta$', r'$\Delta\dot R$']
    y_cols = ['dR']
    y_tex = [r'$\Delta R$']

    v_ot = VisualiserBigData(data)
    v_ot.set_style(markersize=8, alpha=0.4)

    v_ot.plot_by_group(x_cols, y_cols, gr_col='group')

    v_ot.decorate(x_tex, y_tex, legend=True,
                  title=r'Ошибки измерений $\Delta X (R, \varepsilon, \theta)$',
                  file_name='img/multiplot_by_group.png',
                  bbox_inches='tight')


def test_scatter(data):
    print('Тест функции test_scatter_colored')

    x_cols = ['r', 'epsilon', 'theta', 'r1']
    x_tex = [r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$']
    y_cols = 'dR'
    y_tex = [r'$\Delta R$']

    v_ot = VisualiserBigData(data)
    v_ot.set_style(linestyle='None', markersize=8, alpha=0.6)

    v_ot.scatter_colored(x_cols, y_cols, colored_col='r1')
    v_ot.decorate(x_tex, y_tex, legend=True,
                  title=r'Функция contiues $\Delta X (R, \varepsilon, \theta)$',
                  file_name='img/plotdata_scatter.png',
                  bbox_inches='tight')



def test_multiplot_overlay(data):
    print('Тест функции test_multiplot_overlay')

    v_ot = VisualiserBigData(data)
    v_ot.set_style(markersize=10, alpha=0.7)

    v_ot.plot('r', ['dR', 'dEpsilon', 'dTheta', 'dR1'],
                   labels=[r'$\Delta R$', r'$\Delta\varepsilon$',
                           r'$\Delta\theta$', r'$\Delta\dot R$'],
                   shared_ax='Y')
    v_ot.decorate([r'$R$'],
                  [r'$\Delta R$', r'$\Delta\varepsilon$',
                   r'$\Delta\theta$', r'$\Delta\dot R$'],
                  legend=True,
                  title=r'График от одного аргумента $\Delta X (R)$',
                  file_name='img/plot.png',
                  bbox_inches='tight')


def test_all_themes(data):
    print('Тест всех цветовых схем')

    x_cols = ['r', 'epsilon', 'theta', 'r1']
    x_tex = [r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$']
    y_cols = ['dR', 'dEpsilon', 'dTheta']
    y_tex = [r'$\Delta R$', r'$\Delta\varepsilon$', r'$\Delta\theta$']

    themes = ['white', 'aqua', 'mars', 'dark_space', 'contrast', 'vacuum']

    for theme in themes:
        set_style(theme)
        plt.rcParams['figure.figsize'] = [12, 8]

        v_ot = VisualiserBigData(data)
        v_ot.set_style(markersize=5, alpha=0.6)

        v_ot.plot(x_cols, y_cols, shared_ax='Y')
        v_ot.decorate(x_tex, y_tex, legend=True,
                      title=f'Тема: {theme}',
                      file_name=f'img/theme_{theme}.png',
                      bbox_inches='tight',
                      close=True)


def demo_neon_glow():
    set_style('dark_space')
    plt.rcParams['figure.figsize'] = [12, 8]

    x = np.linspace(0, 3, 20)
    y = np.sin(x)

    plt.scatter(x, y, color='orange', s=1)

    patcher = AmazingPatcher()
    patcher.apply()
    x = [0, 0.5, 1, 1.5, 2, 2.5, 3]
    for i in range(5):
        plt.plot(x, [0.2*xi*(i+0.1) for xi in x], '+', markersize=5)
        plt.plot(x, [0.15*xi*(i+0.1) for xi in x], '.', markersize=1)
    patcher.restore()

    plt.legend()
    plt.title("Фирменный стиль PornRLS")
    plt.xlabel(r'$\Delta X$')
    plt.ylabel(r'$\Delta \alpha$')
    plt.grid(True)
    plt.show()


if __name__ == "__main__":

    data = pd.read_csv('data/example_data.csv', sep=';')
    print(data)

    set_style('aqua')
    plt.rcParams['figure.figsize'] = [12, 8]
    test_multiplot(data)

    test_multiplot_overlay(data)

    test_plot_by_group(data)

    test_scatter(data)

    test_all_themes(data)

    set_style('dark_space')
    plt.rcParams['figure.figsize'] = [12, 8]
    patcher = AmazingPatcher()
    patcher.apply()
    test_multiplot(data)
    patcher.restore()

    set_style('vacuum')
    plt.rcParams['figure.figsize'] = [12, 8]
    test_multiplot(data)

    demo_neon_glow()
