# visualising the scenarios gives us the following discrete cases:
# 1. Exact match: nums[middle] == target -> return middle immediately
# 2. Left half [left..middle] is sorted (nums[left] <= nums[middle]):
#    - target lies inside [nums[left], nums[middle]) -> discard right half (right = middle - 1)
#    - target lies outside that range -> discard left half (left = middle + 1)
# 3. Right half [middle..right] is sorted (nums[left] > nums[middle]):
#    - target lies inside (nums[middle], nums[right]] -> discard left half (left = middle + 1)
#    - target lies outside that range -> discard right half (right = middle - 1)
# 4. Loop terminates (left > right) -> target not in array, return -1

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while (left <= right):
            middle = (left + right) // 2

            if (nums[middle] == target):
                return middle

            # left half is sorted
            if (nums[left] <= nums[middle]):
                if nums[left] <= target < nums[middle]:
                    right = middle - 1
                else:
                    left = middle + 1
            # right half is sorted
            else:
                if (nums[middle] < target <= nums[right]):
                    left = middle + 1
                else:
                    right = middle - 1

        return -1