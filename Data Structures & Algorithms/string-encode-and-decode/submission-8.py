class Solution:

    def encode(self, strs: List[str]) -> str:
        sol = []
        for s in strs:
            sol.append(str(len(s)))
            sol.append('#')
            sol.append(s)
        return ''.join(sol)

    def decode(self, s: str) -> List[str]:
        solution = []
        start = 0
        while start < len(s):
            end = start
            while s[end] != '#':
                end += 1
            length = int(s[start:end])
            start = end + 1
            solution.append(s[start:start+length])
            start = start+length
        return solution


