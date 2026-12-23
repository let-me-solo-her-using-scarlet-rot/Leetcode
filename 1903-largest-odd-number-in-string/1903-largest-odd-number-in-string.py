class Solution:
    def largestOddNumber(self, num: str) -> str:
        copy = num

        while copy[0] == "0":
            if len(copy) == 1:
                return ""
            copy = copy[1:]
            
        for i in range(len(copy)-1, -1, -1):
            if int(copy[i]) % 2 != 0:
                return copy[:i+1]
        return ""
            
            