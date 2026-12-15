from collections import Counter
class Solution:
    def numPairsDivisibleBy60(self, time: list[int]) -> int:
        """
        x + y = 60
        x + y = 120
        ...
        x +y = 1000
        """
        counter = Counter(time)
        res = 0
        for t in time:
            for cand in range(60, 1001, 60):
                freq = counter.get(cand - t, 0)
                res += freq
                if cand - t == t:
                    res -= 1

        return res // 2
