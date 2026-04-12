# Cassandra Santillano
#casantillano@csu.fullerton.edu
from collections import deque

def fire_burn_time(forest):
    rows = len(forest)
    columns = len(forest[0])
    q = deque()
    healthyTrees = 0
    days = 0
    # right, left, down, up
    directions = [(0,1), (0,-1), (1,0), (-1,0)]
    
    # track burned and healty trees
    for row in range(rows):
        for column in range(columns):
            if forest[row][column] == 2:
                q.append((row, column))
            elif forest[row][column] == 1:
                healthyTrees += 1
    # if no healthy trees return 0
    if healthyTrees == 0:
        return days
    
    # simulate burn
    while q:
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < columns and forest[nr][nc] == 1:
                    forest[nr][nc] = 2
                    healthyTrees -=1
                    q.append((nr, nc))
        days += 1

    # if cant reach all healthy trees return -1
    if healthyTrees != 0:
        return -1
    else:
        return days-1
    

def delivery_route():
    pass

if __name__ == "__main__":
    testForest1 = [[2,1,1],[1,1,0],[0,1,1]]
    testForest2 = [[2,1,1],[0,1,1],[1,0,0]]
    testForest3 = [[0,2]]

    print(f'Input: {testForest1}')
    print(f'Result: {fire_burn_time(testForest1)}')
    print(f'Input: {testForest2}')
    print(f'Result: {fire_burn_time(testForest2)}')
    print(f'Input: {testForest3}')
    print(f'Result: {fire_burn_time(testForest3)}')