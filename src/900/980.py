class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:
        cache = dict()
        n_row = len(grid)
        n_col = len(grid[0])

        for r in range(n_row):
            for c in range(n_col):
                if grid[r][c] == 1:
                    grid[r][c] = -1
                    s_r = r
                    s_c = c
                if grid[r][c] == 2:
                    g_r = r
                    g_c = c
    
        mask = self.enc(grid)
        return self.traverse(s_r, s_c, g_r, g_c, mask, n_row, n_col, cache)
    
    
    def traverse(self, r, c, g_r, g_c, mask, n_row, n_col, cache):
        key = (r, c, mask)
        if key in cache:
            return cache[key]
        if (r, c) == (g_r, g_c):
            cnt = 0
            for i in range(n_row * n_col):
                if mask & (1 << i):
                    cnt += 1
            if cnt == n_row * n_col -1:
                cache[key] = 1
                return 1
        
        grid = self.dec(mask, g_r, g_c, n_row, n_col)
        result = 0

        grid[r][c] = -1
        for d_r, d_c in [[-1, 0], [0, 1], [1, 0], [0, -1]]:
            s_r = r + d_r
            s_c = c + d_c
            if 0 <= s_r < n_row and 0 <= s_c < n_col and grid[s_r][s_c] != -1:
                new_mask = self.enc(grid)
                result += self.traverse(s_r, s_c, g_r, g_c, new_mask, n_row, n_col, cache)
        grid[r][c] = 0
        cache[key] = result
        return result

    def enc(self, grid):
        n_row = len(grid)
        n_col = len(grid[0])
        result = 0
        for r in range(n_row):
            for c in range(n_col):
                if grid[r][c] == -1:
                    result |= 1 << (n_col * r + c)
        return result
    
    def dec(self, mask, g_r, g_c, n_row, n_col):
        grid = [[0] * n_col for _ in range(n_row)]
        grid[g_r][g_c] = 2
        for i in range(n_row * n_col):
            if mask & (1<<i):
                r = i // n_col
                c = i % n_col
                grid[r][c] = -1
        return grid
