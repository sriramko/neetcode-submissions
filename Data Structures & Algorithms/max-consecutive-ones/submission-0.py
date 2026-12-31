class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = 0
        curr = 0
        n = len(nums)
        for i in range(n):
            if nums[i] == 0:
                curr = 0
                continue
            curr += 1
            res = max(res, curr)
        return res