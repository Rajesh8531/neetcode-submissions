class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for ch in t:
            need[ch] = need.get(ch,0) + 1
        
        required = len(need)
        formed = 0

        have = {}
        best_start = 0
        best_length = float('inf')
        start = 0

        for end in range(len(s)):
            ch = s[end]
            have[ch] = have.get(ch,0) + 1
            if ch in need and need[ch] == have[ch]:
                formed += 1
            
            while formed == required:
                if end - start + 1 < best_length:
                    best_length = end-start+1
                    best_start = start
                
                have[s[start]] -= 1
                if s[start] in need and have[s[start]] < need[s[start]]:
                    formed -= 1
                start += 1
        
        if best_length == float('inf'):
            return ""
        return s[best_start:best_start+best_length]