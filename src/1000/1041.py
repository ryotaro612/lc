
class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        n = len(instructions)
        x, y, d, i = 0, 0, 0, 0
        x2, y2, d2, i2 = 0, 0, 0, 0
        
        cnt = 0
        for _ in range(n*10):
            x, y, d = self.move(x, y, d, instructions[i])
            i = (i + 1) % n
            for _ in range(2):
                x2, y2, d2 = self.move(x2, y2, d2, instructions[i2])
                i2 += 1
                i2 %= n
            
            if (x, y, d) == (x2, y2, d2):
                cnt += 1
            if cnt == 2:
                return True

        print(cnt)
        return False

    def move(self, x, y, d, inst):
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        if inst == 'G':
            x += directions[d][0]
            y += directions[d][1]
            return x, y, d
        if inst == 'L':
            return x, y, (d + 4 - 1) % 4
        return x, y, (d+1) % 4
