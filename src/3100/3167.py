from collections import defaultdict
class Solution:
    def betterCompression(self, compressed: str) -> str:
        freq = defaultdict(int)
        n = len(compressed)
        start_alpha = [i for i, c in enumerate(compressed) if c.isalpha()]
        for i, v in enumerate(start_alpha):
            if i < len(start_alpha) - 1:
                freq[compressed[v]] += int(compressed[v+1:start_alpha[i+1]])
            else:
                freq[compressed[v]] += int(compressed[v+1:])
        
        result = []
        for c in sorted(freq.keys()):
            result.append(c + str(freq[c]))
        
        return ''.join(result)
