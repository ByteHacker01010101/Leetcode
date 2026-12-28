class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = gap = cover = 0

        for i in range(n):
            cover += diff[i]
            if cover == 0:
                gap += 1
            else:
                ans += (gap + 2) // 3
                gap = 0

        return ans + (gap + 2) // 3