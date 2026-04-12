# AMAZING PLOT

- функции убодной отрисовки нескольких данных из DataFrame
- стили
- эффекты свечения графиков


## VisualiserBigData

Класс для удобной отрисовки нескольких величин от нескольких аргументов

plot_df(data, x_col, y_col, **kwargs):

plot_dual(data, x_col, y1_col, y2_col, title='', color1="tab:blue", color2="tab:red", show=True, **args):

plot_with_start_label(data, x_col, y_col, time_format='%Y-%m-%d %H:%M:%S', **kwargs):

plot_with_group(data, x_col, y_col, gr_col, **kwargs):

multiplot_by_group(data, x_cols, y_col, gr_col, share=True, **kwargs):

class VisualiserBigData:
    __init__(self, data: pd.DataFrame):

    set_style(self, **kwargs):

    plot(self, x: str, y: str, label=None, **kwargs):

    multiplot(self, x, y, labels = None, **kwargs):

    multiplot_by_group(self, x_col, y_col, gr_col, **kwargs):

    multiplot_by_group_NEW(self,

    _get_discrete_colors(self, n):

    plot_discrete_colored(self, x_col: str, y_col: str, colored_param: str, **kwargs):

    plot_continuous_colored(self, x_col: str, y_col: str, color_col: str,

    decorate(self, x_labels: list = None, y_labels: list = None,
                 legend: bool = False,
                 title: Union[str, List[str]] = '',
                 grid: bool = True,
                 show: bool = True,
                 file_name: str = None,
                 close: bool = False ):


decorate_plot(xlabel: str = None,
                  ylabel: str = None,
                  title: str = None,
                  legend: bool = False,
                  file_name: str = None,
                  show: bool = True,
                  grid: bool = False,
                  close: bool = False):


set_limits(LIM_X, LIM_Y):


## Стили

## Неоновая подсветка графиков




## Установка пакета
Для установки пакета необходимо склонировать данный
репозиторий, войти в корневой каталог PornRLS

Теперь зависимостями и окружением PornRLS управляет Poetry. Добавьте pornrls как локальную зависимость с параметром --path:
```
poetry add /путь/до/amazing_plot --path
```

Poetry автоматически установит amazing_plot в виртуальное окружение стороннего проекта в editable-режиме (изменения в коде сразу видны). Проверка:

```
poetry run python -c "import amazing_plot; print(amazing_plot.__version__)"
```

### Альтернативный способ без Poetry.

Если Poetry не используется или не хотите добавлять зависимость через Poetry, выполните в виртуальном окружении стороннего проекта (поставит пакет в режиме разработки):

```
pip3 install -e /абсолютный/путь/до/amazing_plot
```

