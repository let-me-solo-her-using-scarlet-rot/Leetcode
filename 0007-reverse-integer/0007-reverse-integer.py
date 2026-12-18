class Solution:
    def reverse(self, x: int) -> int:
        s = 0
        sign = -1 if x < 0 else 1
        x = abs(x)
        while x > 0:
            r = x % 10
            if s > (2**31-1-r)//10:
                return 0
            s = s * 10 + r
            x = x // 10
        return sign * s