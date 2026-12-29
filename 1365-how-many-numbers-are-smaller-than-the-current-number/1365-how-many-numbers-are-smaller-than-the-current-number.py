class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        sort = sorted(nums)
        output = []
        d = {}
        for i in range(len(sort)):
            if sort[i] not in d:
                d[sort[i]] = i
        for j in nums:
            output.append(d[j])
        return output
        