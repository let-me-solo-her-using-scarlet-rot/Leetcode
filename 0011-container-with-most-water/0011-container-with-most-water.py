class Solution:
    def maxArea(self, height: list[int]) -> int:
        pnt1 = 0
        pnt2 = len(height)-1
        volume = 0
        while pnt1 < pnt2:
            new_volume = min(height[pnt1], height[pnt2]) * (pnt2 - pnt1)
            if new_volume > volume:
                volume = new_volume
            if height[pnt1] < height[pnt2]:
                pnt1 += 1
            else:
                pnt2 -= 1
        return volume
