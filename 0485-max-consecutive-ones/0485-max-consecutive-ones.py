class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        pnt = 0
        count = 0
        output = 0
        n = len(nums)
        if len(nums) > 0:
            while pnt < n:
                if nums[pnt] == 1:
                    count += 1
                    pnt += 1 
                    output = max(output, count)
                else:
                    pnt += 1
                    count = 0
            return output
        return 0
            
            