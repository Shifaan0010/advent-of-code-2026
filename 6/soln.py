from copy import deepcopy
import itertools
import math
import sys
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

from collections import defaultdict

def visualize(graph):
    G = nx.Graph()
    for node in graph:
        for n in graph[node]:
            G.add_edge(node, n)

    pos = nx.spring_layout(G, method="energy", seed=4)
    
    nx.draw(G, pos=pos, node_size=10)
    plt.show()


def floyd(graph):
    dists = [[
        0 if a == b 
        else 
            1 if a in graph[b] 
            else math.inf 
        for b in graph.keys()]
    for a in graph.keys()]

    for k in range(len(graph.keys())):
        for a in range(len(graph)):
            for b in range(len(graph)):
                dists[a][b] = min(dists[a][k] + dists[k][b], dists[a][b])

    return dists


def bfs_dists(graph, start):
    visited = { start: 0 }

    queue = [start]
    while queue:
        node = queue.pop(0)

        for neigh in graph[node]:
            if neigh not in visited:
                visited[neigh] = visited[node] + 1
                queue.append(neigh)

    return visited


def remove_node(graph, node):
    for n in graph[node]:
        if n in [279, 234]:
            print(f'[remove, {node}, graph[{n}]: {graph[n]}, graph[{node}]: {graph[node]}]')

        graph[n].remove(node)


    graph.pop(node)

def graph_to_grid(graph):
    graph = deepcopy(graph)

    corner = min(graph, key=lambda node: len(graph[node]))

    positions = { corner: (0, 0) }
    prev_right_down, _ = sorted(graph[corner], key=lambda k: len(graph[k]))

    while corner != None:
        if len(graph[corner]) == 1:
            # print(f'end {corner}', graph)

            right = corner
            r_pos, y = positions[corner]

            while len(graph[right]) == 1:
                next_right = list(graph[right])[0]

                remove_node(graph, right)
                right = next_right

                r_pos += 1

                positions[right] = (r_pos, y)

            break
        elif len(graph[corner]) != 2:
            size = max(x for (x, y) in positions.values()) + 1

            print('NON CORNER', corner)
            # print(*graph.items(), sep='\n')
            # print(positions)

            # grid = [[-1 for _ in range(size)] for _ in range(size)]
            # for k, (x, y) in positions.items():
            #     grid[x][y] = k
            #
            # print(*grid, sep='\n')

            
            raise Exception()

        x, y = positions[corner]

        right, down = sorted(graph[corner], key=lambda k: len(graph[k]))
        if right != prev_right_down:
            right, down = down, right

        remove_node(graph, corner)


        print(f'{corner} right: {right}, down: {down}, prev_right_down: {prev_right_down}')
        # print(len(graph))

        positions[right] = (x + 1, y)
        positions[down] = (x, y + 1)

        print('row:', corner, end=' ')

        assert len(graph[right]) == 2
        assert len(graph[down]) <= 2

        prev_right_down = max(graph[right], key=lambda k: len(graph[k]) + (2 if down in graph[k] else 0))
        print(f'prev_right_down: {prev_right_down}')

        r_pos = x + 1
        down_curr = down
        while len(graph[right]) == 2:
            next_right, down_curr = sorted(graph[right], key=lambda k: len(graph[k]) + (2 if down_curr in graph[k] else 0))
            # print(f'right: {right}')
            print(right, end=' ')

            remove_node(graph, right)
            right = next_right

            r_pos += 1

            positions[right] = (r_pos, y)

        print()

        remove_node(graph, right)

        corner = down


    return positions


def grid_pos_2026(graph):
    positions = graph_to_grid(graph)
    # size = max(x for (x, y) in positions.values()) + 1

    # print(positions)

    # grid = [[-1 for _ in range(size)] for _ in range(size)]
    # for k, (x, y) in positions.items():
    #     grid[x][y] = k
    #
    # print(*grid, sep='\n')

    a = np.array(positions[1])
    b = np.array(positions[2])
    c = np.array(positions[3])

    a_mapped = np.array((47, 30))
    b_mapped = np.array((29, 59))
    c_mapped = np.array((56, 35))

    x = np.array([[*a, 1], [*b, 1], [*c, 1]]).T
    y = np.array([[*a_mapped, 1], [*b_mapped, 1], [*c_mapped, 1]]).T

    print(x, y)

    # Mx = y
    # M = yx^-1
    M = np.matmul(y, np.linalg.inv(x))

    print(np.matmul(M, np.array([*positions[2026], 1])))


graph = defaultdict(set)

for line in sys.stdin:
    a, connected = line.strip().split('-')

    for b in connected.split(','):
        graph[int(a)].add(int(b))
        graph[int(b)].add(int(a))


# visualize(graph)

# print(len(graph.keys()))

# dists = zip(graph.keys(), floyd(graph))
# print(min(dists, key=lambda t: sum(t[1])))

# dists = { k: bfs_dists(graph, k) for k in graph }

# center = min(graph.keys(), key=lambda k: max(dists[k].values()))
# width = max(dists[center].values())
# print('part 1', center, width)
#
# print(max(dists[1].values()))
# print(max(dists[2].values()))
# print(max(dists[3].values()))

# print({k: v for k, v in graph.items() if len(v) == 2})

print(grid_pos_2026(graph))
