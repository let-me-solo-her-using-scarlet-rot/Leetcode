class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        l = 0
        r = k-1
        n = len(blocks)-1
        black, white = 0, 0
        for block in blocks[:k]:
            if block == "B":
                black += 1
            else:
                white += 1
        max_count = black
        while r < n:
            if blocks[l] == "B":
                black -= 1
            else:
                white -= 1
            l += 1
            r += 1
            if blocks[r] == "B":
                black += 1
            else:
                white += 1
            max_count = max(max_count, black)
        return k-max_count

                