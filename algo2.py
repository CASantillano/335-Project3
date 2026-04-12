# Cassandra Santillano
#casantillano@csu.fullerton.edu
from collections import deque

def cheapest_route(testRoutes, src, dst, k):
    # build graph
    graph = {}
    for start, end, cost in testRoutes:
        if start not in graph:
            graph[start] = []
        if end not in graph:
            graph[end] = []
        graph[start].append((end, cost))

    cheapest = {}
    # appends (current, cost, stops)
    q = deque()
    q.append((src, 0, 0))
    
    while q:
        current, cost, stops = q.popleft()
        #skip if too many stops
        if stops > k:
            continue
        #
        for neighbor, price in graph[current]:
            newCost = cost + price
            #continue if new cost is cheaper
            if neighbor not in cheapest or newCost < cheapest[neighbor]:
                cheapest[neighbor] = newCost
                q.append((neighbor, newCost, stops + 1))
    # return chepest cost
    if dst in cheapest:
        return cheapest[dst]
    else:
        return -1

if __name__ == "__main__":
    testRoutes = [[0,1,100],[1,2,100],[0,2,500]]
    src = 0
    dst1 = 2
    dst3 = 3
    k1 = 1
    k2 = 0
    print(f'Input: {testRoutes, src, dst1, k1}')
    print(f'Result: {cheapest_route(testRoutes, src, dst1, k1)}')
    print(f'Input: {testRoutes, src, dst1, k2}')
    print(f'Result: {cheapest_route(testRoutes, src, dst1, k2)}')
    print(f'Input: {testRoutes, src, dst1, k2}')
    print(f'Result: {cheapest_route(testRoutes, src, dst3, k1)}')