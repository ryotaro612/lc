import heapq
import math
class Solution:
    def minMovesToCaptureTheQueen(self, a: int, b: int, c: int, d: int, e: int, f: int) -> int:
        
        result = self.djkstra(a-1, b-1, e-1, f-1,  c-1, d-1, [[-1, 0], [0, 1], [1, 0], [0, -1]])
        result2 = self.djkstra(c-1, d-1, e-1, f-1, a-1, b-1, [[1, 1], [1, -1], [-1, -1], [-1, 1]])

        return min(result, result2)
    
    def djkstra(self, r, c, g_r, g_c, o_r, o_c, directions):
        grid = [[float('inf')] * 8 for _ in range(8)]
        heap = []
        grid[r][c] = 0
        heapq.heappush(heap, (0, r, c))
        orig_r = r
        orig_c = c
        while heap:
            dist, r, c = heapq.heappop(heap)
            if grid[r][c] < dist:
                continue
            
            # print(directions)
            for d_r, d_c in directions:
                c_r = r
                c_c = c
                while 0 <= c_r + d_r < 8 and 0 <= c_c + d_c < 8:
                    c_r += d_r
                    c_c += d_c
                    if dist + 1 < grid[c_r][c_c]:
                        grid[c_r][c_c] = dist + 1
                        heapq.heappush(heap, (grid[c_r][c_c], c_r, c_c))
        
        
        d1 = math.sqrt((o_r -orig_r)**2 + (o_c - orig_c)**2)
        d2 = math.sqrt((g_r - orig_r)**2 + (g_c - orig_c)**2)
        # print(grid[g_r][g_c])
        # print(((o_r -orig_r)/d1, (o_c - orig_c)/d1), ((g_r - orig_r)/d2, (g_c - orig_c)/d2))
        if grid[g_r][g_c] == grid[o_r][o_c] == 1:
            if abs((g_r - orig_r)/d2 - (o_r -orig_r)/d1) < 0.0001 and abs((g_c - orig_c)/d2 - (o_c - orig_c)/d1) < 0.0001:
                if d1 < d2:
                    return 2

        return grid[g_r][g_c]
