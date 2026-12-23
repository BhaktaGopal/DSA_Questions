1926. Nearest Exit from Entrance in Maze

You are given an m x n matrix maze (0-indexed) with empty cells (represented as '.') and walls (represented as '+'). You are also given the entrance of the maze, where entrance = [entrancerow, entrancecol] denotes the row and column of the cell you are initially standing at.

In one step, you can move one cell up, down, left, or right. You cannot step into a cell with a wall, and you cannot step outside the maze. Your goal is to find the nearest exit from the entrance. An exit is defined as an empty cell that is at the border of the maze. The entrance does not count as an exit.

Return the number of steps in the shortest path from the entrance to the nearest exit, or -1 if no such path exists.


SOLUTION
from collections import deque

class Solution:
    def nearestExit(
        self, maze: list[list[str]], entrance: list[int]
    ) -> int:

        n, m = len(maze), len(maze[0])

        visited = set()
        q = deque()

        mv = [(0,1),(1,0),(0,-1),(-1,0)]

        q.append((0, (entrance[0], entrance[1])))
        visited.add(tuple(entrance))

        while q:

            d, (x,y) = q.popleft()

            if entrance != [x,y]:
                if x == 0 or x == n-1 or y == 0 or y == m-1:
                    return d

            for i,j in mv:

                nx = x+i
                ny = y+j

                if 0 <= nx < n and 0 <= ny < m:

                    if maze[nx][ny] == '.' and (nx,ny) not in visited:

                        visited.add((nx,ny))
                        q.append((d+1,(nx,ny)))

        return -1