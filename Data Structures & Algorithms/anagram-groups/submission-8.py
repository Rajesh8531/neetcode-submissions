class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        cache = {}
        for s in strs:
            hashed = self.buildHash(s)
            if hashed not in cache:
                cache[hashed] = []
            cache[hashed].append(s)
        
        sol = []
        for v in cache.values():
            sol.append(v)
        return sol

    def buildHash(self,s):
        countArray = [0] * 26
        for char in s:
            countArray[ord(char) - ord('a')] += 1

        return tuple(countArray)






