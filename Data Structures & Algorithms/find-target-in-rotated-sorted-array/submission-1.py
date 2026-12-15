# Goal: return the index of a target value, in a rotated sorted array
#
# Questions/info:
# - input validation needed? -> no
# - nums array sorted ascending
# - nums can be rotated n times
# - take care of both normal as well as rotated scenario
#
# Initial plan:
# - find 2 subarrays that are sorted
# - binary search on left sorted half
# - binary search on right sorted half
# - return index if found
# - Time: O(4 log n) = O(log n)
# - Space: O(1)

# [3,4,5,6,1,2]

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        targetIndex = -1
        currentMin = nums[-1]
        currentMinIndex = len(nums) - 1

        left = 0
        right = len(nums) -1

        # find boundary of sorted subarrays
        while (left <= right):
            middle = (left + right) // 2

            # find the start of our subarrays
            if (nums[middle] <= currentMin):
                currentMin = nums[middle]
                currentMinIndex = middle
                right = middle - 1
            else:
                left = middle + 1
        
        # if list is NOT rotated, we perform base binary search
        left_two = 0
        right_two = len(nums) - 1

        if currentMinIndex == 0:
            while (left_two <= right_two):
                middle = (left_two + right_two) // 2

                # return early, we found the target value's index
                if (nums[middle] == target):
                    return middle
                elif (nums[middle] < target):
                    left_two = middle + 1
                else:
                    right_two = middle - 1

        # else perform binary search on each subarray
        else:
            # perform binary search on left subarray
            left_three = 0
            right_three = currentMinIndex - 1

            while (left_three <= right_three):
                middle = (left_three + right_three) // 2

                if (nums[middle] == target):
                    return middle
                elif (nums[middle] < target):
                    left_three = middle + 1
                else:
                    right_three = middle - 1

            # perform binary search on right subarray
            left_four = currentMinIndex
            right_four = len(nums) - 1

            while (left_four <= right_four):
                middle = (left_four + right_four) // 2

                if (nums[middle] == target):
                    return middle
                elif (nums[middle] < target):
                    left_four = middle + 1
                else:
                    right_four = middle - 1

        # return targetIndex
        return targetIndex

        