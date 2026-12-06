def distanceVector(network):
    distances = {} #dictionary to store distances between routers
    nextHop ={}

    for router in network: # we go through every router
        distances[router] = {}
        nextHop[router] = {}

        for destination in network: # we go through every possiable destination
            if router == destination:# if the router is the same as the destination then the distance is zero
                distances[router][destination] = 0
                nextHop[router][destination] = "-"

            elif destination in network[router]: # if the destination is a direct neighbor
                distances[router][destination] = network[router][destination]
                nextHop[router][destination] = destination
            else: # if we didn't get the destination then the distance is infinity
                distances[router][destination] = float("inf")
                nextHop[router][destination] = None
    changed = True
    iterations = 0
    while changed:
        changed =False
        iterations+= 1
        for router in network:
            for neighbor in network[router]:
                for destination in network:
                    newCost = network[router][neighbor] + distances[neighbor][destination]
                    if newCost < distances[router][destination]:
                        distances[router][destination] = newCost
                        nextHop[router][destination] = neighbor
                        changed = True
        print("Iteration:",iterations)
        print(distances)
    print("Total iterations:",iterations)
    return distances, nextHop
def getPath(source, destination,nextHop):
    if nextHop[source][destination] is None:
        return "No path"
    path = [source]
    current = source
    while current != destination:
        current = nextHop[current][destination]
        path.append(current)
    return "->".join(path)



