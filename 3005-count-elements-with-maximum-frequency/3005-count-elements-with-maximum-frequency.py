class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        d = {}
        f = 0
        mf = 0
        for i in nums:
            d[i] = d.get(i, 0) + 1
        
        for e in d:
            if d[e] == f:
                mf  += f
            elif d[e] > f:
                f = max(d[e], f)
                mf = f
        
        return mf