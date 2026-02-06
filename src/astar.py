# astar.py

import heapq

def a_star_search(graph, start, goal):
    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    g_cost = {start: 0}

    nodes_expanded = 0

    while open_list:
        _, current = heapq.heappop(open_list)
        nodes_expanded += 1

        if current == goal:
            return reconstruct_path(came_from, current), g_cost[current], nodes_expanded

        for neighbor, cost in graph.get_neighbors(current):
            tentative_g = g_cost[current] + cost

            if neighbor not in g_cost or tentative_g < g_cost[neighbor]:
                g_cost[neighbor] = tentative_g
                f_cost = tentative_g + graph.get_heuristic(neighbor)
                heapq.heappush(open_list, (f_cost, neighbor))
                came_from[neighbor] = current

    return None, float('inf'), nodes_expanded


def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path
