from collections import Counter, deque

class Solution:
    def findMinStep(self, board: str, hand: str) -> int:
        def clean(s: str) -> str:
            while True:
                n = len(s)
                i = 0
                changed = False
                next_parts = []
                while i < n:
                    j = i
                    while j < n and s[j] == s[i]:
                        j += 1
                    if j - i >= 3:
                        changed = True
                    else:
                        next_parts.append(s[i:j])
                    i = j
                s = "".join(next_parts)
                if not changed or not s:
                    return s

        start_hand = Counter(hand)
        initial_board = clean(board)
        if not initial_board:
            return 0

        queue = deque([(initial_board, start_hand, 0)])
        visited = {(initial_board, tuple(sorted(start_hand.items())))}

        while queue:
            curr_board, curr_hand, steps = queue.popleft()

            for i in range(len(curr_board) + 1):
                for color, count in curr_hand.items():
                    if count == 0:
                        continue

                    left_same = i > 0 and curr_board[i - 1] == color
                    right_same = i < len(curr_board) and curr_board[i] == color
                    between_same = (
                        0 < i < len(curr_board)
                        and curr_board[i - 1] == curr_board[i]
                    )

                    if not (left_same or right_same or between_same):
                        continue

                    next_board = clean(curr_board[:i] + color + curr_board[i:])
                    if not next_board:
                        return steps + 1

                    next_hand = curr_hand.copy()
                    next_hand[color] -= 1
                    state_key = (next_board, tuple(sorted(next_hand.items())))

                    if state_key not in visited:
                        visited.add(state_key)
                        queue.append((next_board, next_hand, steps + 1))

        return -1