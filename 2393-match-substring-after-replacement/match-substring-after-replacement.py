from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = defaultdict(set)
        for old_ch, new_ch in mappings:
            allowed[old_ch].add(new_ch)

        n, m = len(s), len(sub)
        for start in range(n - m + 1):
            matched = True
            for idx in range(m):
                src = sub[idx]
                dst = s[start + idx]
                if src != dst and dst not in allowed[src]:
                    matched = False
                    break
            if matched:
                return True

        return False