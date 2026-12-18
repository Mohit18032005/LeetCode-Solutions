class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]
        INF = 10**30
        dp = [INF] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            best = INF
            cost_i = pref_cost[i]
            for r in range(i, n):
                cur_subarray = (pref_nums[r + 1] + k) * (pref_cost[r + 1] - cost_i)
                suffix_shift = k * (total_cost - pref_cost[r + 1])
                cand = dp[r + 1] + cur_subarray + suffix_shift
                if cand < best:
                    best = cand
            dp[i] = best

        return dp[0]