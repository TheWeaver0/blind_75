class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
                
        rows = len(grid)
        cols = len(grid[0])
        my_queue = deque()
        for i in range(rows):
                for j in range(cols):
                        if grid[i][j] == "1":
                            islands += 1
                            my_queue.append((i, j))
                            while(my_queue):
                               x, y = my_queue.popleft()
                               if x < 0 or x >= rows or y < 0 or y >= cols or grid[x][y] == "0":
                                    continue
                               grid[x][y] = "0"
                               my_queue.append((x-1, y))
                               my_queue.append((x+1, y))
                               my_queue.append((x, y-1))
                               my_queue.append((x, y+1))

        return islands