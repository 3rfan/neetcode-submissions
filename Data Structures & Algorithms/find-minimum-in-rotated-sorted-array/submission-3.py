# Goal: return min value from a rotated (sorted array)
#
# Info: 
# - array can be rotated between 1-n times where n is length of array
# - we do NOT want a O(n) solution
# - numbers in array are unique
#
# Initial plan:
# - find a way to understand how many times an array is rotated
# - if we can find the inversion of the list, we will find the 2 sorted sublists, and the minimum will be the first item in right sublist
# - keep a "currentMin" value and update that on each iteration
# - Time: O(log n)
# - Space: O(1)

class Solution:
    def findMin(self, nums: List[int]) -> int:
        currentMin = nums[-1]

        left = 0
        right = len(nums) - 1

        while (left <= right):
            middle = (left + right) // 2
            
            if (nums[middle] <= currentMin):
                currentMin = nums[middle]
                right = middle - 1
            else:
                left = middle + 1


        return currentMin