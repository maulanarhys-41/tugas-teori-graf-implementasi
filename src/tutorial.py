from graph import (
    create_graph,
    get_degree,
    dfs_traversal,
    bfs_traversal,
    find_shortest_path,
    visualize_graph
)

def main():
    edges = [(1,2), (1,3), (2,4), (3,5), (4,5)]

    G = create_graph(edges)

    print("=== GRAPH INFO ===")
    print("Degree node 1:", get_degree(G, 1))
    print("DFS dari node 1:", dfs_traversal(G, 1))
    print("BFS dari node 1:", bfs_traversal(G, 1))
    print("Shortest path 1 ke 5:", find_shortest_path(G, 1, 5))

    print("Menampilkan graph dan menyimpan ke graph.png...")
    visualize_graph(G)

if __name__ == "__main__":
    main()