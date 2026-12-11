# Goal: return minimum banana-eating-per-hour value 'k' to finish all the bananas within the given 'h' hours
#
# Initial plan:
# - find upper bound of bananas through which we would DEFINITELY finish within time
# - that is the value of the largest pile
# - through binary search, lower that amount until we hit the absolute minimum
# - loop through the list for every candidate k that we are considering, count amount of hours, if amount of hours is less than our max hours h, we update our minAmountK value
# - Time: O(n log n), n = max amount of bananas in a pile
# - Space: O(1)

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # get our upperBound
        maxSpeed = max(piles)
        # set our k value to this 
        minAmountK = maxSpeed

        # setup binary search
        left = 1
        right = maxSpeed

        while (left <= right):
            k = (left + right) // 2
            
            # we setup the hours needed for the current k 
            currentHours = 0

            # iterate through list to count amount of hours needed
            # with the current k-bananas-per-hour value
            # we round UP instead of floor division
            for b in piles:
                currentHours += (-(-b // k))

            # as long as current hours is below the max allowed h
            # we update our new minAmountK and check if we
            # can get even smaller amount k by moving right pointer
            if currentHours <= h:
                minAmountK = k
                right = k - 1
            else:
                left = k + 1

        return minAmountK


