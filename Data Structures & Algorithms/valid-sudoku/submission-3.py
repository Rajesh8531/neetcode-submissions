class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        hashMap = {}
        for row in range(len(board)):
            for col in range(len(board[0])):
                currentElement = board[row][col]
                currentRow = f'x{row}'
                currentCol = f'y{col}'
                currentMatrix = f'{row // 3}{ col // 3}'
                if currentElement == '.':
                    continue
                if currentRow not in hashMap:
                    hashMap[currentRow] = set()
                if currentCol not in hashMap:
                    hashMap[currentCol] = set()
                if currentMatrix not in hashMap:
                    hashMap[currentMatrix] = set()
                if currentElement in hashMap[currentRow] or currentElement in hashMap[currentCol] or currentElement in hashMap[currentMatrix]:
                    return False
                
                hashMap[currentRow].add(currentElement)
                hashMap[currentCol].add(currentElement)
                hashMap[currentMatrix].add(currentElement)
        return True