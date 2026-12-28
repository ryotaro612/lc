class Solution:
    def smallestString(self, s: str) -> str:
        text = [c for c in s]
        n = len(text)
        for i, c in enumerate(text):
            if i == n - 1 or self.shift(c) < c:
                text[i] = self.shift(c)
                for j in range(i+1, n):
                    if self.shift(text[j]) < text[j]:
                        text[j] = self.shift(text[j])
                    else:
                        break
                return ''.join(text)    

    
    def shift(self, c):
        i = (ord(c) - 1 - ord('a') + 26) % 26
        return chr(ord('a') + i)
