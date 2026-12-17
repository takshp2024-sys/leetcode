from collections import deque
from typing import List

class Solution:
    def updateBoard(self, board: List[List[str]], click: List[int]) -> List[List[str]]:
        m, n = len(board), len(board[0])
        r0, c0 = click

        if board[r0][c0] == "M":
            board[r0][c0] = "X"
            return board

        dirs = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1),
        ]

        def count_adjacent_mines(r: int, c: int) -> int:
            mines = 0
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == "M":
                    mines += 1
            return mines

        queue = deque([(r0, c0)])
        # Mark initial cell visited immediately to avoid re-queuing
        mines0 = count_adjacent_mines(r0, c0)
        if mines0 > 0:
            board[r0][c0] = str(mines0)
            return board
        board[r0][c0] = "B"

        while queue:
            r, c = queue.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == "E":
                    mines = count_adjacent_mines(nr, nc)
                    if mines > 0:
                        board[nr][nc] = str(mines)
                    else:
                        board[nr][nc] = "B"
                        queue.append((nr, nc))

        return board