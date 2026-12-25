class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = {}
        for c in strs:
            key = ''.join(sorted(c))
            d.setdefault(key, []).append(c)
        return list(d.values())

