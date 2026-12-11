class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        all_time_highest = 0
        gain.insert(0, 0)
        for i in range(1, len(gain)):
            gain[i] = gain[i-1] + gain[i]
            if gain[i] > all_time_highest:
                all_time_highest = gain[i]
        return all_time_highest
        