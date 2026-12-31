class Solution:
    def minimumEffort(self, tasks: list[list[int]]) -> int:
        lb = sum([ac for ac, _ in tasks]) - 1
        tasks.sort(key=lambda t: t[1] - t[0], reverse=True)
        ub = lb + 1 + sum([mi for _, mi in tasks]) + 1
        # print(lb, ub)
        # print(tasks)
        """
        32, 22, 12, 4, 2, 1
        """
        while ub - lb > 1:
            mid = (ub + lb) // 2
            temp = mid
            ok = True
            for ac, mi in tasks:
                if temp < mi or temp < ac:
                    ok = False
                    break
                temp -= ac
            
            if ok:
                ub = mid
            else:
                lb = mid
        return ub
                
