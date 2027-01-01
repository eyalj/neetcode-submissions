from collections  import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rottens = self.find_all_Rotten(grid)
        q = deque()
        for rotten in rottens:
            q.append(rotten)

        max_step = 0
        while q:
            rotten = q.popleft()
            i,j,step = rotten[0],rotten[1],rotten[2]
            max_step = max(max_step,step)
            if i +1 < len(grid) and grid[i+1][j] == 1:
                q.append((i+1,j,step+1))
                grid[i+1][j] = 2
            if i -1 >=0 and grid[i-1][j] == 1:
                q.append((i-1,j,step+1))
                grid[i-1][j] = 2
            if j + 1 < len(grid[i]) and grid[i][j+1] == 1:
                q.append((i,j+1,step+1))
                grid[i][j+1] = 2
            if j-1 >=0 and grid[i][j-1] == 1:
                q.append((i,j-1,step+1))
                grid[i][j-1] = 2

        for row in grid:
            if 1 in row:
                return -1
        return max_step


    def find_all_Rotten(self,grid:List[List[int]]) -> List[Tuple[int]]:
        rottens = []
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 2:
                    rottens.append((i,j,0))
        return rottens
        