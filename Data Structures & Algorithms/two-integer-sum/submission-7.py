class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        cache = {}
        for i, num in enumerate(nums):
            required = target - num
            if required in cache:
                return [cache[required],i]
            cache[num] = i
        
        