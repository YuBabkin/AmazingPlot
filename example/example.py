import matplotlib.pyplot as plt
import pandas as pd

from amazing_plot import *


def plot_for_adjustment(data):

    x_cols = ['r', 'epsilon', 'theta', 'r1']
    x_tex = [r'$R$', r'$\varepsilon$', r'$\theta$', r'$\dot R$']
    y_cols = ['dR', 'dEpsilon', 'dTheta', 'dR1']
    y_tex = [r'$\Delta R$', r'$\Delta\varepsilon$', r'$\Delta\theta$', r'$\Delta\dot R$']

    v_ot = VisualiserBigData(data)
    v_ot.set_style(marker='.', markersize=3, alpha=0.4)

    # print(' все данные, сплит по X ')
    # v_ot.multiplot(x_cols, y_cols, labels=y_tex, split_ax='X')
    # v_ot.decorate(x_tex, y_tex, legend=True, title=title)
    # print(' все данные, сплит по Y ')
    # v_ot.multiplot(x_cols, y_cols, labels=y_tex,split_ax='Y')
    # v_ot.decorate(x_tex, y_tex, legend=True, title=title)

    for i, y in enumerate(y_cols):
        v_ot.multiplot(x_cols, y, labels=y_tex[i])
        v_ot.decorate(x_tex, y_tex[i], title=r'$\Delta X (R, \varepsilon, \theta)$')


def simple_plot():
    x = np.linspace(0, 3, 20)
    y = np.sin(x)


    plt.scatter(x, y, color='orange', s=1)

    patcher = AmazingPatcher()
    patcher.apply()
    x = [0, 0.5, 1, 1.5, 2, 2.5, 3]
    for i in range(5):
        # pplot(x, [0.2*xi*(i+0.1) for xi in x])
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

    data = pd.read_csv('data/data.csv', sep=';')
    print(data)

    set_style('white')
    plot_for_adjustment(data)

    set_style('dark_space')
    patcher = AmazingPatcher()
    patcher.apply()
    plot_for_adjustment(data)
    patcher.restore()


    simple_plot()