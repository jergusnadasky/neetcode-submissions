class Solution:

    

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS = len(grid)
        COLS = len(grid[0])

        visit = set()

        q = deque()


        def addLand(row, col):
            if (row < 0 or row == ROWS or 
                col < 0 or col == COLS or 
                (row,col) in visit or grid[row][col] == -1):
                return
            visit.add((row,col))
            q.append([row,col])
            

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append([r,c])
                    visit.add((r,c))

        dist = 0
        while q:
            for i in range(len(q)):
                row,col = q.popleft()

                grid[row][col] = dist

                addLand(row + 1, col)
                addLand(row - 1, col)
                addLand(row, col + 1)
                addLand(row, col - 1)
            dist += 1

        