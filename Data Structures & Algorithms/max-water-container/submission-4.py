# Goal: return the max amount of water/area that we can fill
# input: array of bar heights
# 
# Need to do:
# - calculate width and height of container to do width x height and return max area
#
# Questions:
# - input validation needed? -> no, length of height array between 2 and 100k
#
# Initial plan:
# - instantiate maxArea = 0
# - 2 pointers, left and right
# - while right < len(heights)
#   - calculate newArea and set MaxArea to max(MaxArea, newArea)
#   - if right > left, set left to right
#   - move right to the right
# - return maxArea
#
# Improved plan:
# - move pointers inwards towards eachother 
# - calculate newArea compare with maxArea, set new MaxArea
# - update the smaller value pointer and bring it towards the larger one
# - return maxArea
# - Time: O(n), n = length of heigts
# - Space: O(1)

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        left = 0
        right = len(heights) - 1

        while (left < right):
            width = right - left
            height = min(heights[left], heights[right])
            newArea = width * height
            maxArea = max(maxArea, newArea)

            if (heights[right] >= heights[left]):
                left += 1
            else:
                right -= 1

        return maxArea

        