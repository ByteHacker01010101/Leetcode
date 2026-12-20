class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_of_mins(arr: list[int]) -> int:
            n = len(arr)
            stack: list[int] = []
            total = 0

            for i in range(n + 1):
                cur = arr[i] if i < n else float('-inf')

                while stack and arr[stack[-1]] > cur:
                    mid = stack.pop()
                    left_bound = stack[-1] if stack else -1
                    left = mid - left_bound
                    right = i - mid
                    total += arr[mid] * left * right

                stack.append(i)

            return total

        sum_min = sum_of_mins(nums)
        sum_max = -sum_of_mins([-x for x in nums])
        return sum_max - sum_min