import matplotlib.pyplot as plt

def plot_bar_from_dict(data, title, xlabel, ylabel):
    """
    data: dict like {label: value}
    Produces a bar chart using the same color pattern you used.
    """
    colors = ['green', 'red', 'yellow', 'blue']
    colors = colors * (len(data) // len(colors) + 1)
    colors = colors[:len(data)]

    plt.bar(data.keys(), data.values(), color=colors)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.show()
