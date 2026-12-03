class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lookup = set(nums)
        maxLength = 0
        for num in nums:
            if num - 1 in lookup:
                continue
            runningLength = 0
            currentNum = num
            while currentNum in lookup:
                runningLength += 1
                currentNum += 1
            maxLength = max(runningLength,maxLength)
        return maxLength
            
        