class Solution:
    def goodIndices(self, nums: list[int], k: int) -> list[int]:
        """
        left i right
        """
        n = len(nums)
        left  = k - 1
        while 0 < left and nums[left-1] >= nums[left]:
            left -= 1
        
        res = []
        right = k + 1

        for i in range(k, n-k):
            if nums[i-2] < nums[i-1]:
                left = i - 1

            right = max(i+1, right)
            while right < n - 1 and nums[right] <= nums[right+1]:
                right += 1
            
            # print(i, left, right)
            if k == 1 or (i - left >= k and right - i >= k):
                res.append(i)
        
        return res
