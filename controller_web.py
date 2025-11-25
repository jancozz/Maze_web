import streamlit as st
from model.graph import Graph
from model.algorithms import (
    generate_maze_dfs, generate_maze_kruskal,
    solve_maze_bfs, solve_maze_astar
)

class MazeControllerWeb:

    def __init__(self):
        self.graph = None

    def generate_maze(self, width, height, algorithm, passages_ratio):
        self.graph = Graph(width, height)

        if algorithm == "DFS":
            generate_maze_dfs(self.graph, passages_ratio)
        elif algorithm == "Kruskal":
            generate_maze_kruskal(self.graph, passages_ratio)
        else:
            st.error(f"Algoritmo '{algorithm}' no soportado.")
            return None

        return self.graph

    def solve_maze(self, algorithm):
        if not self.graph:
            st.error("Primero debes generar un laberinto.")
            return None, None

        start = self.graph.entry
        end   = self.graph.exit

        if algorithm == "ASTAR":
            path, visited = solve_maze_astar(self.graph, start, end)
        elif algorithm == "BFS":
            path, visited = solve_maze_bfs(self.graph, start, end)
        else:
            st.error("Algoritmo de resolución no soportado.")
            return None, None

        if not path:
            st.warning("No existe camino entre entrada y salida.")

        return path, visited
