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
        # State: start both runners 1 step past head (index 0) so slow == fast doesn't trigger immediately
        slow, fast = nums[0], nums[0]

        # Phase 1: advance runners at 1x and 2x speed until they collide inside the cycle
        # (fast < len(nums) is always True since all values are in [1, n], so loop exits via break)
        while (fast < len(nums)):
            # 1 step at a time
            slow = nums[slow]
            # 2 steps at a time
            fast = nums[nums[fast]]

            # State: both pointers landed on the same index -> cycle confirmed, exit Phase 1
            if (slow == fast):
                break

        
        # Phase 2: leave slow at the Phase 1 meeting spot and place finder back at the start
        finder = nums[0]

        # State: distance from start to cycle entrance == distance from meeting spot to cycle entrance
        while finder != slow:
            # Move both pointers 1 step at a time at equal speed
            finder = nums[finder]
            slow = nums[slow]

        # State: finder == slow right at the cycle entrance (the index pointed to twice = duplicate number)
        return finder

        