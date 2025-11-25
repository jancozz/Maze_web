import matplotlib.pyplot as plt
import matplotlib.patches as patches

CELL_SIZE = 0.25     # Tamaño pequeño
WIDTH = 20
HEIGHT = 20

def draw_maze(graph, path=None, visited=None, step=None):
    fig, ax = plt.subplots(figsize=(4, 4), facecolor='black')
    ax.set_facecolor('black')
    ax.set_aspect('equal')
    ax.axis('off')

    # Dibujar paredes
    for x in range(graph.width):
        for y in range(graph.height):
            node = (x, y)
            neighbors = graph.neighbors(node)
            cx, cy = x * CELL_SIZE, y * CELL_SIZE

            # Paredes en blanco
            if (x, y - 1) not in neighbors:
                ax.plot([cx, cx + CELL_SIZE], [cy + CELL_SIZE, cy + CELL_SIZE], color="white")
            if (x, y + 1) not in neighbors:
                ax.plot([cx, cx + CELL_SIZE], [cy, cy], color="white")
            if (x + 1, y) not in neighbors:
                ax.plot([cx + CELL_SIZE, cx + CELL_SIZE], [cy, cy + CELL_SIZE], color="white")
            if (x - 1, y) not in neighbors:
                ax.plot([cx, cx], [cy, cy + CELL_SIZE], color="white")

    # Visitados
    if visited:
        for vx, vy in visited:
            rect = patches.Rectangle(
                (vx * CELL_SIZE + CELL_SIZE * 0.25,
                 vy * CELL_SIZE + CELL_SIZE * 0.25),
                CELL_SIZE * 0.5, CELL_SIZE * 0.5,
                facecolor="yellow"
            )
            ax.add_patch(rect)

    # Camino animado
    if path:
        if step is None:
            step = len(path)
        for i in range(1, min(step, len(path))):
            x0, y0 = path[i - 1]
            x1, y1 = path[i]
            ax.plot([x0 * CELL_SIZE + CELL_SIZE / 2,
                     x1 * CELL_SIZE + CELL_SIZE / 2],
                    [y0 * CELL_SIZE + CELL_SIZE / 2,
                     y1 * CELL_SIZE + CELL_SIZE / 2],
                    color="#57FF32", linewidth=2)

    # Entrada / salida
    if graph.entry:
        ex, ey = graph.entry
        ax.add_patch(patches.Circle(
            (ex * CELL_SIZE + CELL_SIZE / 2,
             ey * CELL_SIZE + CELL_SIZE / 2),
            radius=CELL_SIZE / 3, facecolor="#54AFFF"
        ))
    if graph.exit:
        sx, sy = graph.exit
        ax.add_patch(patches.Circle(
            (sx * CELL_SIZE + CELL_SIZE / 2,
             sy * CELL_SIZE + CELL_SIZE / 2),
            radius=CELL_SIZE / 3, facecolor="red"
        ))

    plt.tight_layout()
    return fig


def draw_graph(graph, size=6):
    fig, ax = plt.subplots(figsize=(size, size))
    ax.set_aspect("equal")
    ax.axis("off")

    for (x1, y1), neighbors in graph.adjacency.items():
        for x2, y2 in neighbors:
            ax.plot([x1 + 0.5, x2 + 0.5], [y1 + 0.5, y2 + 0.5],
                    color="gray", linewidth=0.5)

    for x, y in graph.adjacency:
        color = "blue" if (x, y) == graph.exit else \
                "green" if (x, y) == graph.entry else "black"
        ax.plot(x + 0.5, y + 0.5, "o", color=color, markersize=3)

    return fig
