class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:

        d = {}
        for i in arr:
            d[i] = d.get(i, 0) + 1
        
        for j in d:
            if d[j] > int(len(arr)/4):
                return j

        