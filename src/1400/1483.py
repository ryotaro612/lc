class TreeAncestor:

    def __init__(self, n: int, parent: list[int]):
        self.g = [[] for _ in range(n)]
        for i, p in enumerate(parent):
            if i:
                self.g[p].append(i)
        self.links = [[] for _ in range(n)]
        self.setup(0, -1)
    
    def setup(self, node, parent):
        if parent != -1:
            self.links[node].append(parent)
            i = 0
            while len(self.links[self.links[node][i]]) > i:
                self.links[node].append(self.links[self.links[node][i]][i])
                i+= 1

        for child in self.g[node]:
            self.setup(child, node) 

    def getKthAncestor(self, node: int, k: int) -> int:
        while k:
            if node == 0:
                return -1
            n = len(self.links[node])
            while (1<<(n-1)) > k:
                n-=1
            n -= 1
            k -= 1<<n
            node = self.links[node][n]
        return node


# Your TreeAncestor object will be instantiated and called as such:
# obj = TreeAncestor(n, parent)
# param_1 = obj.getKthAncestor(node,k)
