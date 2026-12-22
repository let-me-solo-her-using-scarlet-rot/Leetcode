class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        i = 0
        n = len(nums)
        while  i < n:
            x = nums[i]
            if x <= 0 or x > n:
                i += 1
            elif nums[x-1] == x:
                i += 1
            else:
               nums[x-1], nums[i] = nums[i], nums[x-1]

        for j in range(n):
            if nums[j] != j+1:
                return j+1
        return n + 1

