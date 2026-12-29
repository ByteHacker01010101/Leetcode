from typing import List
import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        count = np.zeros(1, dtype=np.int8)
        for _ in range(n):
            count = np.concatenate((count, count + 1))

        dp = np.full(1 << n, -1, dtype=np.int64)
        dp[0] = 0

        for k in range(n):
            layer = np.flatnonzero(count == k)
            layer = layer[dp[layer] >= 0]

            for v in range(n):
                bit = 1 << v
                ok = ((layer & bit) == 0) & ((layer & pre[v]) == pre[v])
                src = layer[ok]
                dst = src | bit
                dp[dst] = np.maximum(dp[dst], dp[src] + score[v] * (k + 1))

        return int(dp[-1])