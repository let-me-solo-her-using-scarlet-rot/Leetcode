class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = {}
        for i in strs:
            cnt = [0] * 26
            for c in i:
                cnt[ord(c)-ord('a')] += 1
            key = tuple(cnt) # a list cannot be passed in dictionary
            d.setdefault(key, []).append(i)
        return list(d.values())
