class Solution:
    def longestPalindrome(self, word1: str, word2: str) -> int:
        """
        dp[i][j] word1+word2[i:j]
        word1[0..len(word1)] word2[0..len(word2)]
        dp[i+1][j] + 2
        """
        n1 = len(word1)
        n2 = len(word2)
        dp = [[-float('inf')] * (n1+n2) for _ in range(n1+n2)]
        result = 0
        word = word1 + word2
        cache = defaultdict(lambda: defaultdict(lambda: -1))
        for i in range(n1):
            for j in range(n1, n1+n2):
                if word[i] == word[j]:
                    result = max(result, self.rec(i+1, j, word, cache) + 2)
        return result
        
    def rec(self, i, j, word, cache):
        if cache[i][j] != -1:
            return cache[i][j]           
        if j < i:
            return -float('inf')
        if i == j:
            cache[i][j] = 0
            return cache[i][j]
        if i + 1 == j:
            cache[i][j] = 1
            return cache[i][j]
        if word[i] == word[j-1]:
            cache[i][j] = 2 + self.rec(i+1, j-1, word, cache)
            return cache[i][j]
        
        cache[i][j] = max(self.rec(i+1,j, word, cache), self.rec(i, j-1, word, cache))
        return cache[i][j]
        

        
