class Solution:
    def checkRecord(self, n: int) -> int:
        MOD = 1_000_000_007

        # dp[a][l]: a in {0, 1} absences, l in {0, 1, 2} consecutive trailing 'L's
        dp = [[0] * 3 for _ in range(2)]
        dp[0][0] = 1  # Empty prefix

        for _ in range(n):
            nxt = [[0] * 3 for _ in range(2)]

            for a in range(2):
                for l in range(3):
                    ways = dp[a][l]
                    if ways == 0:
                        continue

                    # 'P': resets consecutive 'L' streak
                    nxt[a][0] = (nxt[a][0] + ways) % MOD

                    # 'L': extends streak if < 3 consecutive lates
                    if l < 2:
                        nxt[a][l + 1] = (nxt[a][l + 1] + ways) % MOD

                    # 'A': allowed once total absences stay < 2
                    if a == 0:
                        nxt[1][0] = (nxt[1][0] + ways) % MOD

            dp = nxt

        return sum(dp[a][l] for a in range(2) for l in range(3)) % MOD