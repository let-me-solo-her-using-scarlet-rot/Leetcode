class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        prefix_sum = [0] * (max(nums)+1)
        o = []

        d = {}
        for i in nums:
            d[i] = d.get(i, 0) + 1
        
        for j in nums:
            prefix_sum[j] = d[j]

        for k in range(1, len(prefix_sum)):
            prefix_sum[k] = prefix_sum[k-1] + prefix_sum[k]

        for l in nums:
            if l == 0:
                o.append(0)  
            else: 
                o.append(prefix_sum[l-1])
        return o
        