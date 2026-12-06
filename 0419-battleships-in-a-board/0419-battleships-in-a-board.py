class Solution:
    def countBattleships(self, board: List[List[str]]) -> int:
        count = 0
        m, n = len(board), len(board[0])
        
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'X':
                    # Check if there is an 'X' to the left
                    if j > 0 and board[i][j - 1] == 'X':
                        continue
                    # Check if there is an 'X' above
                    if i > 0 and board[i - 1][j] == 'X':
                        continue
                    # If neither, it's the start of a new battleship
                    count += 1
                    
        return count