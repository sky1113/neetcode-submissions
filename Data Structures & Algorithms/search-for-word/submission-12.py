class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def dfs(row, col, visited, curr):
            if ((row, col) in visited
                or len(curr) >= len(word)
                or board[row][col] != word[len(curr)]):
                return False
            
            curr.append(board[row][col])
            visited.add((row, col))
            if len(curr) == len(word):
                return True
            
            for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                if (0 <= row + dy < len(board)
                    and 0 <= col + dx < len(board[0])
                    and dfs(row + dy, col + dx, visited, curr)):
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