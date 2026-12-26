class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        buckets = [[] for i in range(len(nums) + 1)]

        d = {}
        for j in nums:
            d[j] = d.get(j, 0) + 1

        for key, v in d.items():
            buckets[v].append(key)
        
        output = []

        for m in range(len(buckets)-1, 0, -1):
            for num in buckets[m]:
                output.append(num)

                if k == len(output):
                    return output


        