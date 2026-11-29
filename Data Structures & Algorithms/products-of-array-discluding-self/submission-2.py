# Goal: return an output array, where output[i] is the product of all numbers of nums, except nums[i]
# 
# Information:
# - input valid? no empty/null nums? -> yes
# - integers of nums, between -30 and 30
#
# Initial plan:
# - bruteforce: loop over the input array n times (for each output array item)
# - except for index of output item, we take the product of the input items, then append it to the output item index
# - Time: O(n^2)
# - Space: O(1)
# 
# Optimized plan:
# - we compute the product of the full input list (all of the items) maxProduct
# - construct output list:
#   - divide maxProduct by nums[i] for output list position i
#   - take care of 0 edge case, both in multiply as well as division
#     - we count amount of 0's in input:
#       - if 0: we simply append maxProduct // nums[i]
#       - if > 1: whole array will be 0's, so return array of 0's
#       - if == 1: all positions will be 0's except the 0 position itself, that one will be maxProduct
# - Time: O(n)
# - Space: O(1)

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        maxProduct = 1
        zeroCount = 0

        for num in nums:
            if num != 0:
                maxProduct *= num
            else:
                zeroCount += 1

        if (zeroCount > 1):
            return [0] * len(nums)

        if (zeroCount == 0):
            for j in range (len(nums)):
                result.append(maxProduct // nums[j])
            return result

        for i in range(len(nums)):
            if nums[i] == 0:
                result.append(maxProduct)
            else:
                result.append(0)

        return result
        