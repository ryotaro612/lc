import heapq

class Solution:
    def minimumCost(self, n: int, highways: list[list[int]], discounts: int) -> int:
        """
        """
        heap = []
        g = [[] for _ in range(n)]
        for a, b, toll in highways:
            g[a].append([b, toll])
            g[b].append([a, toll])
            
        d = [[float('inf')] * (discounts+1) for _ in range(n)]
        d[0][discounts] = 0
        heap = [(0, discounts, 0)]

        while heap:
            cost, discount, node = heapq.heappop(heap)
            if d[node][discount] < cost:
                continue
      
            for succ, toll in g[node]:
                if cost + toll < d[succ][discount]:
                    d[succ][discount] = cost + toll
                    heapq.heappush(heap, (d[succ][discount], discount, succ))
                if discount and cost + toll//2 < d[succ][discount-1]:
                    d[succ][discount-1] = cost + toll//2
                    heapq.heappush(heap, (d[succ][discount-1], discount-1, succ))
        
        return min(d[n-1]) if min(d[n-1]) < float('inf') else -1
    
