class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        arr = [0]*(len(nums)+1)
        arr[0] = 0
        for i in range(1, len(arr)):
            arr[i] = arr[i-1] + nums[i-1]
        for j in range(1, len(arr)):
            if arr[j-1] - (arr[len(nums)] - arr[j]) == 0:
                return j-1
        return -1
            

        