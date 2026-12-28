class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * n

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                if right + 1 < n:
                    diff[right + 1] -= 1

        coverage = 0
        dark_len = 0
        ans = 0

        for x in diff:
            coverage += x
            if coverage == 0:
                dark_len += 1
            else:
                ans += (dark_len + 2) // 3
                dark_len = 0

        ans += (dark_len + 2) // 3
        return ans
