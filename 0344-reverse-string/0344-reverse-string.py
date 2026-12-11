class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        pnt1 = 0
        pnt2 = len(s)-1
        while pnt1 < pnt2:
            s[pnt1], s[pnt2] = s[pnt2], s[pnt1]
            pnt1 += 1
            pnt2 -= 1
        return s
        