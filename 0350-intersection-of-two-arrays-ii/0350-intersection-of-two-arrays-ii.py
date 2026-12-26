from collections import Counter
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        output = []
        c1 = Counter(nums1)
        c2 = Counter(nums2)
        for k in c1:
            if c2[k] > 0:
                for i in range(0, min(c1[k], c2[k])):
                    output.append(k)
        return output