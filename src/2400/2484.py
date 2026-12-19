class Solution:
    def countPalindromes(self, s: str) -> int:
        """
        s[:i] 
        dp[i][d][d2] subseq d, d2
        s[i+1:]
        dp_rev[i][d][d2] subseq d2, d
        dp[i][d][d2] + dp[i][d][d2]
        """
        mod = 10**9 + 7
        n = len(s)
        # 10 -> none
        dp = [[[0] * 11 for _ in range(11)] for _ in range(n+1)]
        dp[0][10][10] = 1
        for i, c in enumerate(s):
            d = ord(c) - ord('0')

            for a in range(10):
                dp[i+1][a][10] += dp[i][a][10]
                for b in range(10):
                    dp[i+1][a][b] += dp[i][a][b]
                    dp[i+1][a][b] %= mod

            dp[i+1][d][10] += dp[i][10][10]
            dp[i+1][10][10] += dp[i][10][10]
            for pre in range(10):
                dp[i+1][pre][d] += dp[i][pre][10]
        
        dp_rev = [[[0] * 11 for _ in range(11)] for _ in range(n+1)]
        dp_rev[n][10][10] = 1
        for i in range(n-1, -1, -1):
            d = ord(s[i]) - ord('0')
            
            for a in range(10):
                dp_rev[i][a][10] += dp_rev[i+1][a][10]
                for b in range(10):
                    dp_rev[i][a][b] += dp_rev[i+1][a][b]
                    dp_rev[i][a][b] %= mod

            dp_rev[i][d][10] += dp_rev[i+1][10][10]
            dp_rev[i][10][10] += dp_rev[i+1][10][10]
            for pre in range(10):
                dp_rev[i][pre][d] += dp_rev[i+1][pre][10]

        result = 0
        for i in range(2, n-2):
            for a in range(10):
                for b in range(10):
                    result += dp[i][a][b] * dp_rev[i+1][a][b]
                    result %= mod
        # print(dp[2][1][0], dp_rev[4][1][0])
        return result
