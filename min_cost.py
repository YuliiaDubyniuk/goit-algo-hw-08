import heapq


def min_connection_cost(cables):
    """Calculate min cable connection costs """
    heapq.heapify(cables)
    total_cost = 0
    while len(cables) > 1:
        # get and add two shortest cables length
        a = heapq.heappop(cables)
        b = heapq.heappop(cables)

        cost = a + b
        total_cost += cost

        # return joined cables to the heap
        heapq.heappush(cables, cost)

    return total_cost


if __name__ == "__main__":
    cables = [4, 3, 1, 6, 2, 5]
    print(
        f"The minimum cost to connect all cables is {min_connection_cost(cables)}")
