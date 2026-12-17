from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left_len = [1] * n
        left_diff = [0] * n
        for i in range(1, n):
            diff = nums[i] - nums[i - 1]
            if i >= 2 and left_diff[i - 1] == diff:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2
            left_diff[i] = diff

        right_len = [1] * n
        right_diff = [0] * n
        for i in range(n - 2, -1, -1):
            diff = nums[i + 1] - nums[i]
            if i + 2 < n and right_diff[i + 1] == diff:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2
            right_diff[i] = diff

        ans = max(max(left_len), max(right_len))
        if ans < n:
            ans += 1

        for i in range(n):
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right_len[i + 1] + 1)
            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    d = span // 2
                    l_count = left_len[i - 1] if (i - 1 == 0 or left_diff[i - 1] == d) else 1
                    r_count = right_len[i + 1] if (i + 1 == n - 1 or right_diff[i + 1] == d) else 1
                    ans = max(ans, l_count + 1 + r_count)

        return min(ans, n)