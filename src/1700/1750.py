from collections import deque
class Solution:
    def minimumLength(self, s: str) -> int:
        que = deque(s)

        while True:
            if len(que) <= 1:
                break
            l = que.popleft()
            r = que.pop()
            if l != r:
                que.appendleft(l)
                que.append(r)
                break
            
            while len(que):
                peek = que.popleft()
                if l != peek:
                    que.appendleft(peek)
                    break
            while len(que):
                peek = que.pop()
                if r != peek:
                    que.append(peek)
                    break   
            
        return len(que)
