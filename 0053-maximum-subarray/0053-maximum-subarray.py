class Solution:
    def maxSubArray(self, nums: list[int]) -> int:

        maximum = float('-inf')
        s = 0

        for i in range(len(nums)):
            s += nums[i]
            if s > maximum:
                maximum = s
            if s < 0:
                s = 0
        return maximum
        