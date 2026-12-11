class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        boats = 0
        pnt1 = 0
        pnt2 = len(people)-1
        people.sort()
        while pnt1 <= pnt2:
            if pnt1 == pnt2:
                boats += 1
                return boats
            else:
                if people[pnt1] + people[pnt2] > limit:
                    pnt2 -= 1
                else:
                    pnt1 += 1
                    pnt2 -= 1
            boats += 1
        return boats


       