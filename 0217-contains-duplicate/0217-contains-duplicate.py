from collections import Counter 
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        freq = Counter(nums)
        for v in freq.values():
            if v > 1:
                return True
        return False
        
        