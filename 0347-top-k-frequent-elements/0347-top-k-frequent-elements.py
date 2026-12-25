class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d = {}
        n = len(nums)
        buckets = [[] for _ in range(n+1)]

        for _ in nums:
            d[_] = d.get(_, 0) + 1

        for num, f in d.items():
            buckets[f].append(num)

        output = []
        for i in range(n, 0, -1):
            for j in buckets[i]:
                output.append(j)

                if len(output) == k:
                    return output
