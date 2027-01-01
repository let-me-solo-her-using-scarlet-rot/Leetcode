from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        d = Counter(nums)
        
        lst = []
        for k, v in d.items():
            if v > len(nums) // 3:
                lst.append(k)
        return lst

        
        