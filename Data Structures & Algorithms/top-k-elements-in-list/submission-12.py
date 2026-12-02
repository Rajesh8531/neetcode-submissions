class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num not in freq:
                freq[num] = 0
            freq[num] += 1
        
        sol = []
        buckets = [[] for _ in range(len(nums) + 1)]
        for key, value in freq.items():
            buckets[value].append(key)
        
        for i in range(len(nums),0,-1):
            for num in buckets[i]:
                sol.append(num)
                if len(sol) == k:
                    return sol
        
        return []
        
        