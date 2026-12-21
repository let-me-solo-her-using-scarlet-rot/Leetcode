class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        n = len(s)
        if len(goal) != len(s):
            return False
        else:
            for i in range(n):
                if goal == s[i:] + s[:i]:
                    return True
            return False
            