class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            left[i] = 2
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            right[i] = 2
            if i + 2 < n and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, max(left) + 1)

        for i in range(1, n - 1):
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2:
                continue
            d = gap // 2
            l = left[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
            r = right[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
            ans = max(ans, l + 1 + r)

        return ans