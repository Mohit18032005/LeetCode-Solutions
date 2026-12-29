class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq_mask = [0] * n
        for u, v in edges:
            prereq_mask[v] |= (1 << u)

        full_mask = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(full_mask):
            cur = dp[mask]
            if cur < 0:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                bit = 1 << i
                if not (mask & bit) and (mask & prereq_mask[i]) == prereq_mask[i]:
                    nmask = mask | bit
                    val = cur + score[i] * pos
                    if val > dp[nmask]:
                        dp[nmask] = val

        return dp[full_mask]