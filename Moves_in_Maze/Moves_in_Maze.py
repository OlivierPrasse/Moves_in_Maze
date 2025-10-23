import sys
import math
from collections import deque

width, height = [int(i) for i in input().split()]

maze = [list(input().strip()) for _ in range(height)]

start_x, start_y = next((x, y) for y in range(height) for x in range(width) if maze[y][x] == "S")

def valid_cell(x, y):
    if x >= 0 and y >= 0 and x < width and y < height:
        return x, y
    if x < 0 and y >= 0 and x < width and y < height:
        return x + width, y
    if x >= 0 and y < 0 and x < width and y < height:
        return x, y + height
    if x >= 0 and y >= 0 and x >= width and y < height:
        return 0, y
    if x >= 0 and y >= 0 and x < width and y >= height:
        return x, 0

def unicode(dist):
    if dist <= 9:
        return chr(dist + 48)
    else:
        return chr(dist + 55)

def bfs(maze, start_x, start_y):
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    queue = deque([(start_x, start_y, 0)])
    maze[start_y][start_x] = '0'
    while queue:
        x, y, dist = queue.popleft()
        for dx, dy in directions:
            new_x, new_y = valid_cell(x + dx, y + dy)
            if  maze[new_y][new_x] == ".":
                new_dist = dist + 1
                maze[new_y][new_x] = unicode(new_dist)
                queue.append((new_x, new_y, new_dist))

bfs(maze, start_x, start_y)
   
for row in maze:
    print("".join(row))


