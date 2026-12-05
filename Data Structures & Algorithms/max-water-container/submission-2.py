class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans = float('-inf')
        start = 0
        end = len(heights) - 1
        while start < end:
            area = min(heights[start],heights[end]) * (end-start)
            if area > ans:
                ans = area
            if heights[start] < heights[end]:
                start += 1
            else:
                end -= 1
        return ans