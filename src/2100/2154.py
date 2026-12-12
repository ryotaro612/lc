from collections import Counter
class Solution:
    def findFinalValue(self, nums: list[int], original: int) -> int:
        res = original
        counter = Counter(nums)

        while res in counter:
            counter[res] -= 1
            res *= 2
        return res
