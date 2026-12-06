# Representing the network topology
network = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "D": 5},
    "C": {"A": 2, "D": 3},
    "D": {"B": 5, "C": 3}
}
def display_network():
# Display each router and its neighbors
    for router in network:
        print("Router:", router)
        print("Neighbors:", network[router])
        print()

def loadNetwork(fileName):
    network = {}
    with open(fileName, "r") as file:
        for line in file:
            router1, router2, cost = line.split()
            cost = int(cost)
            if cost <= 0:
                raise ValueError("Invalid cost")
            if router1 not in network:
                network[router1] = {}
            if router2 not in network:
                network[router2] = {}
            network[router1][router2] =cost
            network[router2][router1] = cost
    return network
def updateCost(network, router1,router2, newCost ):
    if router1 not in network or router2 not in network[router1]:
        print("Link does not exist")
        return False
    if newCost <= 0:
        print("Invalid cost")
        return False
    network[router1][router2] = newCost
    network[router2][router1] = newCost
    return True