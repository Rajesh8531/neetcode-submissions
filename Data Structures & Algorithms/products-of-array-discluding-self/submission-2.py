class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        suffix_array = [1] * len(nums)
        prefix_array = [1] * len(nums)
        for i in range(1,len(nums)):
            prefix_array[i] = nums[i-1] * prefix_array[i-1]
        
        for i in range(len(nums)-2,-1,-1):
            suffix_array[i] = nums[i+1] * suffix_array[i+1]
        
        sol = []
        for i in range(len(nums)):
            sol.append(prefix_array[i] * suffix_array[i])
        return sol