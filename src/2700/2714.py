import heapq
class Solution:
    def shortestPathWithHops(self, n: int, edges: List[List[int]], s: int, d: int, k: int) -> int:
        """
        """
        g = [[] for _ in range(n)]
        for a, b, w in edges:
            g[a].append([b, w])
            g[b].append([a, w])

        destination = d
        d = [[float('inf')] * (k+1) for _ in range(n)]
        d[s][k] = 0
        heap = [(0, -k, s)]
        
        while heap:
            dist, hop, node = heapq.heappop(heap)
            hop = -hop

            if d[node][hop] < dist:
                continue
            
            for succ, w in g[node]:
                if d[succ][hop] > dist + w:
                    d[succ][hop] = dist + w
                    heapq.heappush(heap, (d[succ][hop], -hop, succ))
                if hop and d[succ][hop-1] > dist:
                    d[succ][hop-1] = dist
                    heapq.heappush(heap, (d[succ][hop-1], -(hop-1), succ))
        
        return min(d[destination])
