class Solution:
    def trap(self, heights: List[int]) -> int:
        area = 0
        start = 0
        end = len(heights) - 1
        leftMax = heights[start]
        rightMax = heights[end]
        while start < end:
            if leftMax < rightMax:
                start += 1
                leftMax = max(leftMax, heights[start])
                area += leftMax - heights[start]
            else:
                end -= 1
                rightMax = max(rightMax,heights[end])
                area += rightMax - heights[end]
        return area

        