class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        M = 100000
        first = second = 0

        for num in nums:
            v = abs(num)
            if v > first:
                second = first
                first = v
            elif v > second:
                second = v

        return first * second * M