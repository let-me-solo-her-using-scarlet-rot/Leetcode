class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        times = k % n
        def rotation(l, r):
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1
        rotation(0, n-times-1)
        rotation(n-times, n-1)
        rotation(0, n-1)
        return nums
        