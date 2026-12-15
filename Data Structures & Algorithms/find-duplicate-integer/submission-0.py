# Goal: given an array of integers, return the repeated number
# 
# Info/Questions:
# - there is always exactly 1 repated integer
# - input validation needed? -> no
# - allowed to modify array? -> no
# - len(nums) between 1 and 10000
#
# Initial plan:
# - keep a hashset of seen integers
# - iterate over the nums array
# - if we encounter a value that is already in seen set, we return it
# - Time: O(n)
# - Space: O(n)
#
# Optimized plan:
# - treat array as a linked list
# - every index i (starting at 0) be pointing to a node
# - and for a node i, its next pointer will be at nums[i]
# - left = 0
# - right = 0
# - keep moving left by 1 and keep moving right by 2
# - if nums[left] = nums[right] -> cycle -> duplicate, return this
# - Time: O(n)
# - Space: O(1)

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = nums[0], nums[0]

        while (fast < len(nums)):
            # 1 step at a time
            slow = nums[slow]
            # 2 steps at a time
            fast = nums[nums[fast]]

            if (slow == fast):
                break

        finder = nums[0]

        while finder != slow:
            finder = nums[finder]
            slow = nums[slow]

        return finder

        