class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)

        while left < right:
            mid = (left + right) // 2
            hours_taken = self.timeToEat(piles, mid)
            if hours_taken > h:
                left = mid + 1
            else:
                right = mid
        
        return left

    def timeToEat(self, piles, rate):
        running_total = 0
        for pile in piles:
            time = pile // rate
            leftover = pile % rate
            if leftover != 0:
                time += 1
            running_total += time

        return running_total