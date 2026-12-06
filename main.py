import time
from network import loadNetwork,updateCost
from distance_vector import distanceVector, getPath
from link_state import linkState

def displayTables(network):
    start = time.perf_counter()
    distances,nextHop = distanceVector(network)
    end = time.perf_counter()

    print("Execution time:" ,(end - start) * 1000,"ms")
    for router in distances:
        print("\nRouting table for router", router)
        print("Destination\tNext Hop\tCost\tPath")
        for destination in network:
            print(destination, "\t\t", nextHop[router][destination],"\t\t", distances[router][destination],"\t", getPath(router, destination,nextHop) )
try:
    network = loadNetwork("topology.txt")
except FileNotFoundError:
    print("Topology file not found")
    exit()
except ValueError:
    print("Invalid data in the topology file")
    exit()

while True:
    print("\nNetwork Routing Simulator")
    print("1. Distance Vector")
    print("2. Link State")
    print("3. Update Link cost")
    print("4. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        displayTables(network)
    elif choice == "2":
        linkState(network)
    elif choice == "3":
        router1 = input("Enter the first router: ").upper()
        router2 = input("enter the second router: ").upper()
        try:
            newCost = int(input("Enter the new cost: "))
        except ValueError:
            print("Please enter a valid number")
            continue
        if updateCost(network, router1, router2, newCost):
            print("Cost updated successfully")
            displayTables(network)
            linkState(network)

    elif choice == "4":
        break
    else:
        print("Invalid choice")


