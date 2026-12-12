class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        """
        n
        dp = [0..0] n length
        dp[0..i..n-1]
        """
        n = len(pressedKeys)
        dp = [0] * (n+1)
        dp[0] = 1
        MOD = 1000000000 + 7
        for i, c in enumerate(pressedKeys):
            count = 0
            j = 0
            while j < 4 and i + j < n and pressedKeys[i] == pressedKeys[i + j]:
                j += 1

            dp[i+1] += dp[i]
            dp[i+1] %= MOD
            if 2 <= j:
                dp[i+2] += dp[i]
                dp[i+2] %= MOD
            if 3 <= j:
                dp[i+3] += dp[i]
                dp[i+3] %= MOD
            if 4 <= j and c in {'7', '9'}:
                dp[i+4] += dp[i]
                dp[i+4] %= MOD
        
        return dp[-1]
        
          
