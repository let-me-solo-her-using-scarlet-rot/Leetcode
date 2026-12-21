class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        i = 0
        while i < len(nums):
            x = nums[i]
            if (x <= 0) or (nums[i] > len(nums)):
                i += 1
            else:
                if nums[i] == i + 1:
                    i += 1
                else:
                    if nums[i] == nums[x-1]:
                        i += 1
                    else:
                        nums[i], nums[x-1] = nums[x-1], nums[i]
        
        for j in range(len(nums)):
            if j+1 != nums[j]:
                return j+1
        return len(nums) + 1
