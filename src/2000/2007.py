from collections import defaultdict
class Solution:
    def findOriginalArray(self, changed: list[int]) -> list[int]:
        """
        n = len(changed)
        i == n//2 +i 
        """
        n = len(changed)
        if n % 2:
            return []
        
        changed.sort()
        val_pos = defaultdict(list)
        for i, v in enumerate(changed):
            val_pos[v].append(i)
        used = [False] * n
        result = []
        for i, v in enumerate(changed):
            if used[i]:
                continue
            while val_pos[v*2] and (val_pos[v*2][-1] <= i or used[val_pos[v*2][-1]]):
                val_pos[v*2].pop()

            if val_pos[v*2]:
                result.append(v)
                used[i] = True
                used[val_pos[v*2].pop()] = True
        if len(result) >= n // 2:
            return result[:n//2]
        return []
