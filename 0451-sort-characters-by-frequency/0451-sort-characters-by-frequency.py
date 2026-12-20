class Solution:
    def frequencySort(self, s: str) -> str:

        d ={}
        output = ""
        
        for i in s:
            d[i] = d.get(i, 0) + 1
        
        for _ in d:
            char = max(d, key = d.get)
            output += (char * d[char])
            d[char] = 0
        
        return output
        