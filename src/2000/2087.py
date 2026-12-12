class Solution:
    def minCost(self, startPos: list[int], homePos: list[int], rowCosts: list[int], colCosts: list[int]) -> int:
        """
        |startx - goalx| + |goaly-starty|
        """
        res = 0
        r_s = startPos[0]
        r_g = homePos[0]
        while r_s != r_g:
            if r_s < r_g:
                res += rowCosts[r_s + 1]
                r_s += 1
            else:
                res += rowCosts[r_s - 1]
                r_s -= 1
        
        c_s = startPos[1]
        c_g = homePos[1]
        while c_s != c_g:
            if c_s < c_g:
                res += colCosts[c_s + 1]
                c_s += 1
            else:
                res += colCosts[c_s - 1]
                c_s -= 1
        
        return res
