class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        pos_spd = sorted(list(zip(position, speed)), reverse=True)

        res = 0

        #print(pos_spd)
        threshold = -float('inf')

        for pos, spd in pos_spd:
            time = (target - pos) / spd
            # print(time)
            if threshold < time:
                res += 1
                # print('inc')
                threshold = time
        
        return res
