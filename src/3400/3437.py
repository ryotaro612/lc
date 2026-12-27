class Solution:
    def permute(self, n: int) -> List[List[int]]:
        result = []
        self.rec(result, [i for i in range(1, n+1)], [])
        return sorted(result)
    
    def rec(self, result, remain: list[int], temp: list[int]):
        if not remain:
            result.append(list(temp))
            return

        for e in remain:
            if temp:
                if temp[-1] % 2 == e % 2:
                    continue
                temp.append(e)
                self.rec(result, [r for r in remain if e != r], temp)
                temp.pop()
            else:
                temp.append(e)
                self.rec(result, [r for r in remain if e != r], temp)
                temp.pop()
