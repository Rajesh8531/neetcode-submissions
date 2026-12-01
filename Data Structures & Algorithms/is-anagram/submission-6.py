class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countArray = [0] * 26
        for char in s:
            index = ord(char) - ord('a')
            countArray[index] += 1
        
        for char in t:
            index = ord(char) - ord('a')
            if countArray[index] <= 0:
                return False
            countArray[index] -= 1
        
        for count in countArray:
            if count != 0:
                return False
        return True
        