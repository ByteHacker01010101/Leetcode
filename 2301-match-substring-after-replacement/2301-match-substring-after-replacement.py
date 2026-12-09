from collections import defaultdict
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = defaultdict(set)
        for old, new in mappings:
            mp[old].add(new)

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            ok = True
            for j in range(m):
                a, b = sub[j], s[i + j]
                if a != b and b not in mp[a]:
                    ok = False
                    break
            if ok:
                return True

        return False