from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            # Extend left subarray ending at i - 1 by replacing nums[i]
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Extend right subarray starting at i + 1 by replacing nums[i]
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            # Merge left[i - 1] and right[i + 1] by replacing nums[i]
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return min(ans, n)

