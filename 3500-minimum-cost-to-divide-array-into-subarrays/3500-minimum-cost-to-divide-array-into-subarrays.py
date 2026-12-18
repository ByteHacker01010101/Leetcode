class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)

        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float("inf")
        dp = [INF] * (n + 1)
        dp[0] = 0

        for j in range(1, n + 1):
            for l in range(j):
                cur = dp[l] + P[j] * (C[j] - C[l]) + k * (C[n] - C[l])
                if cur < dp[j]:
                    dp[j] = cur

        return dp[n]