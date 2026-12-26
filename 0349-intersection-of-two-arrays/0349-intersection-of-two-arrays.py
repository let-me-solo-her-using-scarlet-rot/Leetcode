from collections import Counter
class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        output = []
        d1 = Counter(nums1)
        d2 = Counter(nums2)
        for k in d1:
            if d2[k] > 0:
                output.append(k)
        return output