class Solution:
    def reverse(self, x: int) -> int:
        s = 0
        var = 0
        check = x < 0
        if x < 0:
            var = -1 * x
        else:
            var = x
        while var > 0:
            r = var % 10
            if (check and (s > ((((2**31))-r)//10))):
                return 0
            elif not(check) and (s > (((((2**31))-1)-r)//10)):
                return 0
            s = 10 * s + r
            var = var // 10
        if check:
            return -1*s
        return s


            