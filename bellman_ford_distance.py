# Bellman-Ford Algorithm for Distance Vector Routing
def bellman_ford(vertices, edges, source):
    distance = [float('inf')] * vertices
    previous = [None] * vertices
    distance[source] = 0

    for _ in range(vertices - 1):
        updated = False

        for u, v, weight in edges:
            if distance[u] != float('inf'):
                new_distance = distance[u] + weight

                if new_distance < distance[v]:
                    distance[v] = new_distance
                    previous[v] = u
                    updated = True

        if not updated:
            break

    for u, v, weight in edges:
        if distance[u] != float('inf'):
            if distance[u] + weight < distance[v]:
                return None, None, True

    return distance, previous, False


def get_path(previous, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    return path[::-1]


nodes = ["P", "Q", "R", "S", "T", "U", "V"]

edges = [
    (0, 1, 3), (1, 0, 3),
    (0, 2, 6), (2, 0, 6),
    (1, 2, 2), (2, 1, 2),
    (1, 3, 5), (3, 1, 5),
    (2, 3, 4), (3, 2, 4),
    (2, 4, 7), (4, 2, 7),
    (3, 4, 3), (4, 3, 3),
    (3, 5, 6), (5, 3, 6),
    (4, 5, 2), (5, 4, 2),
    (5, 6, 4), (6, 5, 4)
]

print("DISTANCE VECTOR ROUTING - BELLMAN FORD")
print("Network Nodes:", " ".join(nodes))

source_name = input("Enter source node (P-V): ").strip().upper()

if source_name not in nodes:
    print("Invalid source node")
else:
    source = nodes.index(source_name)

    distance, previous, negative_cycle = bellman_ford(
        len(nodes), edges, source
    )

    if negative_cycle:
        print("Negative weight cycle detected")
    else:
        print("\nRouting Table for Router", source_name)
        print("--------------------------------------")
        print("Destination\tCost\tShortest Path")

        for destination in range(len(nodes)):
            if distance[destination] == float('inf'):
                print(nodes[destination], "\t\tINF\tNo path")
            else:
                path = get_path(previous, destination)
                path_names = [nodes[i] for i in path]

                print(nodes[destination], "\t\t",
                      distance[destination], "\t",
                      " -> ".join(path_names))
