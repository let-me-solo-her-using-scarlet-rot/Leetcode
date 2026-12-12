class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        diff = [0] * (n+1)
        for first, last, seats in bookings:
            diff[first-1] += seats
            diff[last] -= seats
        
        r = []
        current = 0
        for i in range(n):
            current += diff[i]
            r.append(current)
        return r


        