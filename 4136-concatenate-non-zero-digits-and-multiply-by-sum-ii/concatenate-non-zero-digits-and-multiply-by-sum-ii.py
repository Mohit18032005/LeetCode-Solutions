class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        m = len(s)

        nz_pos = []
        nz_vals = []
        for idx, ch in enumerate(s):
            if ch != "0":
                nz_pos.append(idx)
                nz_vals.append(int(ch))

        k = len(nz_vals)
        pref_sum = [0] * (k + 1)
        pref_num = [0] * (k + 1)
        pow10 = [1] * (k + 1)

        for i, val in enumerate(nz_vals):
            pref_sum[i + 1] = pref_sum[i] + val
            pref_num[i + 1] = (pref_num[i] * 10 + val) % MOD
            pow10[i + 1] = (pow10[i] * 10) % MOD

        next_nz = [k] * m
        cur = k - 1
        for i in range(m - 1, -1, -1):
            if cur >= 0 and nz_pos[cur] >= i:
                next_nz[i] = cur
                if i == nz_pos[cur]:
                    cur -= 1
            else:
                next_nz[i] = cur + 1 if cur + 1 < k else k

        prev_nz = [-1] * m
        cur = 0
        for i in range(m):
            while cur < k and nz_pos[cur] <= i:
                cur += 1
            prev_nz[i] = cur - 1

        ans = []
        for l, r in queries:
            a = next_nz[l]
            b = prev_nz[r]
            if a > b:
                ans.append(0)
                continue
            length = b - a + 1
            x = (pref_num[b + 1] - pref_num[a] * pow10[length]) % MOD
            digit_sum = (pref_sum[b + 1] - pref_sum[a]) % MOD
            ans.append((x * digit_sum) % MOD)

        return ans