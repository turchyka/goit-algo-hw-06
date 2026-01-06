import networkx as nx
import matplotlib.pyplot as plt

# --- Функція для створення графа метро ---
def create_graph():
    G = nx.Graph()

    # Лінія A (зелена)
    line_A = [
        "Dejvická", "Hradčanská", "Malostranská",
        "Staroměstská", "Můstek", "Muzeum", "Náměstí Míru"
    ]

    # Лінія B (жовта)
    line_B = [
        "Anděl", "Karlovo náměstí", "Národní třída",
        "Můstek", "Náměstí Republiky", "Florenc"
    ]

    # Лінія C (червона)
    line_C = [
        "Vyšehrad", "I. P. Pavlova", "Muzeum",
        "Hlavní nádraží", "Florenc"
    ]

    # --- Функція для додавання лінії з вагою ---
    def add_line(stations, line_name):
        for i in range(len(stations) - 1):
            # вага = 1 (можна замінити на реальний час або відстань)
            G.add_edge(stations[i], stations[i + 1], line=line_name, weight=1)

    add_line(line_A, "A")
    add_line(line_B, "B")
    add_line(line_C, "C")

    return G

# --- Основна частина ---
if __name__ == "__main__":
    G = create_graph()

    start_station = "Dejvická"
    end_station = "Florenc"

    # --- DFS (глибина першого пошуку) ---
    dfs_edges = list(nx.dfs_edges(G, source=start_station))
    dfs_path = [start_station]
    for u, v in dfs_edges:
        if v not in dfs_path:
            dfs_path.append(v)

    # --- BFS (найкоротший шлях за кількістю станцій) ---
    bfs_path = nx.shortest_path(G, source=start_station, target=end_station)

    # --- Dijkstra (найкоротший шлях з урахуванням ваг ребер) ---
    dijkstra_path = nx.dijkstra_path(G, source=start_station, target=end_station, weight='weight')

    # --- Вивід результатів ---
    print("DFS path (глибина):")
    print(dfs_path)
    print(f"Кількість станцій у DFS: {len(dfs_path)}\n")

    print("BFS path (найкоротший / ширина):")
    print(bfs_path)
    print(f"Кількість станцій у BFS: {len(bfs_path)}\n")

    print("Dijkstra path (найкоротший з вагами):")
    print(dijkstra_path)
    print(f"Кількість станцій у Dijkstra: {len(dijkstra_path)}\n")

    # --- Візуалізація ---
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(12, 9))

    # Малюємо весь граф з кольорами ліній метро
    edge_colors = []
    for u, v in G.edges():
        line = G[u][v]["line"]
        if line == "A":
            edge_colors.append("green")
        elif line == "B":
            edge_colors.append("gold")
        else:  # лінія C
            edge_colors.append("red")

    nx.draw(
        G, pos,
        with_labels=True,
        node_size=1200,
        node_color="lightblue",
        font_size=9,
        edge_color=edge_colors,
        width=2
    )

    # Підсвітка DFS шляху (помаранчевий, суцільна)
    dfs_edges_to_draw = list(zip(dfs_path, dfs_path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=dfs_edges_to_draw, edge_color="orange", width=3)

    # Підсвітка BFS шляху (синій, штрихована)
    bfs_edges_to_draw = list(zip(bfs_path, bfs_path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=bfs_edges_to_draw, edge_color="blue", width=3)

    # Підсвітка Dijkstra шляху (фіолетовий, суцільна)
    dijkstra_edges_to_draw = list(zip(dijkstra_path, dijkstra_path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=dijkstra_edges_to_draw, edge_color="purple", width=3)

    plt.title("DFS (помаранчевий), BFS (синій), Dijkstra (фіолетовий) шляхи на графі метро")
    plt.show()
