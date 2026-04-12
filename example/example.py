from amazing_plot import *


if __name__ == "__main__":

    # применение стиля
    # set_white_style()
    # set_aqua_style()
    set_dark_style()
    # set_gray_style()
    # set_contrast_style()




    # Пример графика для теста

    x = np.linspace(0, 3, 20)
    y = np.sin(x)

    with use_amazing_plot():
        plt.scatter(x, y, color='orange', s=1)

    patcher = AmazingPatcher()
    patcher.apply()
    x = [0, 0.5, 1, 1.5, 2, 2.5, 3]
    for i in range(5):
        # pplot(x, [0.2*xi*(i+0.1) for xi in x])
        plt.plot(x, [0.2*xi*(i+0.1) for xi in x], '+', markersize=5)
        plt.plot(x, [0.15*xi*(i+0.1) for xi in x], '.', markersize=1)
    plotSectorRB(pos)
    patcher.restore()

    plt.legend()
    plt.title("Фирменный стиль PornRLS")
    plt.xlabel(r'$\Delta X$')
    plt.ylabel(r'$\Delta \alpha$')
    plt.grid(True)
    plt.show()

