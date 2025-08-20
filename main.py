from collections import deque 
def num_islands(grid, n):
    #track the visited positions on the grid
    visited = [[False for _ in range(n)] for _ in range(n)]

    def bfs(r,c):
        q = deque()
        q.append((r,c))
        #to go up, down, left, right
        directions = [(-1,0), (1,0), (0,-1), (0,1)] 
        while q: 
            cur = q.popleft() 
            R = cur[0] 
            C = cur[1]
            for dr, dc in directions: 
                #the new directions
                new_r = R + dr
                new_c = C + dc
                if 0 <= new_r < n and 0 <= new_c < n and grid[new_r][new_c] == 1 and not visited[new_r][new_c]:
                    visited[new_r][new_c] = True
                    q.append((new_r, new_c))
    #count the amount of islands
    count = 0                       
    for r in range(n):
        for c in range(n):
            if visited[r][c] == False and grid[r][c] == 1:
                visited[r][c] = True
                bfs(r,c)
                count += 1 

    return count

if __name__ == "__main__":
    #size of grid
    n = int(input())
    matrix = [[0 for _ in range(n)] for _ in range(n)]

    # Populate the matrix with user input
    for i in range(n):
        nums = input().split()
        for j in range(n):
            matrix[i][j] = int(nums[j])

    print(num_islands(matrix, n))
