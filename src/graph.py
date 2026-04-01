import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


def create_graph(edges):
    G = nx.Graph()
    G.add_edges_from(edges)
    return G


def get_degree(G, node):
    return G.degree[node]


def dfs_traversal(G, start):
    visited = set()
    result = []

    def dfs(node):
        if node in visited:
            return
        visited.add(node)
        result.append(node)

        for neighbor in sorted(G[node]):  # FIX di sini
            dfs(neighbor)

    dfs(start)
    return result


def bfs_traversal(G, start):
    visited = set([start])
    queue = deque([start])
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)

        for neighbor in sorted(G[node]):  # FIX di sini
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


def find_shortest_path(G, source, target):
    return nx.shortest_path(G, source=source, target=target)


def visualize_graph(G):
    plt.figure()

    pos = nx.spring_layout(G, seed=42)  # biar posisi konsisten

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000,
        font_size=12
    )

    plt.savefig("graph.png")
    plt.show()