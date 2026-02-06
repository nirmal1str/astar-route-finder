# main.py

from graph import Graph
from astar import a_star_search

def main():
    g = Graph()

    # Add edges (graph structure)
    g.add_edge('A', 'B', 1)
    g.add_edge('A', 'C', 3)
    g.add_edge('B', 'D', 3)
    g.add_edge('C', 'D', 1)
    g.add_edge('D', 'E', 2)

    # Heuristic values (estimated distance to goal E)
    g.set_heuristic('A', 7)
    g.set_heuristic('B', 6)
    g.set_heuristic('C', 2)
    g.set_heuristic('D', 1)
    g.set_heuristic('E', 0)

    start = 'A'
    goal = 'E'

    path, cost, nodes = a_star_search(g, start, goal)

    print("Optimal Path:", " -> ".join(path))
    print("Total Cost:", cost)
    print("Nodes Expanded:", nodes)


if __name__ == "__main__":
    main()
