import streamlit as st
import matplotlib.pyplot as plt
from io import BytesIO
import time

from model.graph import Graph
from model.algorithms import (
    generate_maze_dfs, generate_maze_kruskal,
    solve_maze_bfs, solve_maze_astar
)

# ============================
#     CONFIGURACIÓN STREAMLIT
# ============================
st.set_page_config(page_title="Laberinto", layout="wide")

with st.sidebar:
    st.title("Configuración del Laberinto")

    algorithm_generate = st.selectbox("Generar Laberinto", ["DFS", "Kruskal"])
    algorithm_solve = st.selectbox("Resolver Laberinto", ["BFS", "A*"])

    btn_generate = st.button("Generar Laberinto")
    btn_solve = st.button("Resolver Laberinto")

# ============================
#     ESTADO DE LA APP
# ============================
if "graph" not in st.session_state:
    st.session_state.graph = None

maze_placeholder = st.empty()

PASSAGES_RATIO = 0.7


# ============================
#     DIBUJO ESTÁTICO
# ============================
def draw_maze_static(graph):
    """Dibuja SOLO el laberinto, sin camino."""
    fig, ax = plt.subplots(figsize=(4, 4), facecolor="black")  # tamaño original
    ax.set_facecolor("black")
    ax.set_aspect("equal")
    ax.axis("off")

    # Dibujar paredes en blanco
    for x in range(graph.width):
        for y in range(graph.height):
            neighbors = graph.adjacency.get((x, y), [])
            cx, cy = x, y

            if (x, y - 1) not in neighbors:
                ax.plot([cx, cx + 1], [cy, cy], color="white", linewidth=1)
            if (x, y + 1) not in neighbors:
                ax.plot([cx, cx + 1], [cy + 1, cy + 1], color="white", linewidth=1)
            if (x + 1, y) not in neighbors:
                ax.plot([cx + 1, cx + 1], [cy, cy + 1], color="white", linewidth=1)
            if (x - 1, y) not in neighbors:
                ax.plot([cx, cx], [cy, cy + 1], color="white", linewidth=1)

    # Entrada
    if graph.entry:
        x, y = graph.entry
        ax.scatter(x + 0.5, y + 0.5, s=60, color="blue")

    # Salida
    if graph.exit:
        x, y = graph.exit
        ax.scatter(x + 0.5, y + 0.5, s=60, color="green")

    return fig, ax


# ============================
#     ANIMACIÓN RÁPIDA Y NÍTIDA
# ============================
def animate_path(graph, path, visited, placeholder):
    """Animación con blitting: actualizando solo la línea del camino."""

    fig, ax = draw_maze_static(graph)

    # Dibujar visitados una sola vez
    if visited:
        xs, ys = zip(*visited)
        ax.scatter([x + 0.5 for x in xs],
                   [y + 0.5 for y in ys],
                   color="yellow", s=10)

    # Línea vacía de animación
    line, = ax.plot([], [], color="red", linewidth=2)

    # Coordenadas del path
    px = [x + 0.5 for x, y in path]
    py = [y + 0.5 for x, y in path]

    # Animación ultra rápida
    for i in range(1, len(path)):

        # Actualizamos solo la línea, no toda la figura
        line.set_data(px[:i], py[:i])

        # Imagen en alta resolución (cero borrosidad)
        buf = BytesIO()
        fig.savefig(
            buf,
            format="png",
            dpi=220,          # Alta calidad ✔
            bbox_inches=None  # Mantiene proporciones exactas ✔
        )

        placeholder.image(buf.getvalue(), use_container_width=True)

    plt.close(fig)


# ============================
#     GENERAR LABERINTO
# ============================
if btn_generate:
    graph = Graph(20, 20)

    if algorithm_generate == "DFS":
        generate_maze_dfs(graph, PASSAGES_RATIO)
    else:
        generate_maze_kruskal(graph, PASSAGES_RATIO)

    st.session_state.graph = graph

    fig, _ = draw_maze_static(graph)

    buf = BytesIO()
    fig.savefig(
        buf,
        format="png",
        dpi=220,  # MISMO DPI que la animación
        bbox_inches=None
    )
    maze_placeholder.image(buf.getvalue(), use_container_width=True)

    plt.close(fig)

# ============================
#     RESOLVER LABERINTO
# ============================
if btn_solve and st.session_state.graph:

    graph = st.session_state.graph

    if algorithm_solve == "BFS":
        path, visited = solve_maze_bfs(graph, graph.entry, graph.exit)
    else:
        path, visited = solve_maze_astar(graph, graph.entry, graph.exit)

    animate_path(graph, path, visited, maze_placeholder)
