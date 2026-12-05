class Solution:
    def trap(self, heights: List[int]) -> int:
        prefixHeights = [0] * len(heights)
        suffixHeights = [0] * len(heights)
        maxHeight = 0
        for i in range(len(heights)):
            if heights[i] > maxHeight:
                maxHeight = heights[i]
            prefixHeights[i] = maxHeight

        maxHeight = 0
        for i in range(len(heights)-1,-1,-1):
            if heights[i] > maxHeight:
                maxHeight = heights[i]
            suffixHeights[i] = maxHeight
        
        totalArea = 0
        for i in range(len(heights)):
            area = max(min(prefixHeights[i],suffixHeights[i]) - heights[i],0)
            totalArea += area
        return totalArea

        