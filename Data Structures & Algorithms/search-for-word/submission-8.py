class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(row, col, visited, curr):
            if ((row, col) in visited 
                or 0 > row
                or row >= len(board) 
                or 0 > col
                or col >= len(board[0])
                or len(curr) > len(word)
                or board[row][col] != word[len(curr)]):
                return False
            
            curr.append(board[row][col])
            visited.add((row, col))
            if "".join(curr) == word:
                return True
            
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                if dfs(row + dy, col + dx, visited, curr):
                    return True
            visited.remove((row, col))
            curr.pop()
            return False

        for row in range(len(board)):
            for col in range(len(board[0])):
                if board[row][col] == word[0]:
                    if dfs(row, col, set(), []):
                        return True
        return False