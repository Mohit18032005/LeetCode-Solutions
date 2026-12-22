from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        distinct = len(freq)
        if distinct <= k:
            return 0
        return sum(freq[:distinct - k])