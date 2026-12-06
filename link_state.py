import time

def linkState(network):
    start_time = time.perf_counter()
    steps = 0

    for source in network:
        print("\nRouter:", source)
        dist = {n: float("inf") for n in network }
        next_hop = {n: "-" for n in network}
        paths = {n: [] for n in network}
        paths[source] = [source]
        dist[source] = 0
        unvisited = list(network.keys())

        while unvisited:
            curr = unvisited[0]
            for n in unvisited:
                if dist[n] < dist[curr]:
                    curr = n

            steps += 1
            print("Step", steps, "- Visit:", curr, "Cost:", dist[curr])
            unvisited.remove(curr)

            for neighbor in network[curr]:
                new_cost = dist[curr] + network[curr][neighbor]
                if new_cost < dist[neighbor]:
                    dist[neighbor] = new_cost
                    paths[neighbor] = paths[curr] + [neighbor]
                    if curr == source:
                        next_hop[neighbor] = neighbor
                    else:
                        next_hop[neighbor] = next_hop[curr]

        print("Dest | Next Hop | Cost | Path")
        for dest in network:
            path = " -> ".join(paths[dest])
            if not path:
                path = "No path"
            print(dest, "   |", next_hop[dest], "       |", dist[dest], "|", path )

    end_time = time.perf_counter()
    print("\nTotal Steps:", steps)
    print("Execution Time:", (end_time - start_time) * 1000, "ms")


