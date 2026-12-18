from collections import deque
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        INF = 10**30
        prev_dp = [INF] * (n + 1)
        prev_dp[0] = 0
        ans = INF

        def is_redundant(l1, l2, l3) -> bool:
            # Slopes m1 > m2 > m3; remove l2 if intersection(l1, l3) <= intersection(l1, l2)
            m1, b1 = l1
            m2, b2 = l2
            m3, b3 = l3
            return (b3 - b1) * (m1 - m2) <= (b2 - b1) * (m1 - m3)

        for j in range(1, n + 1):
            curr_dp = [INF] * (n + 1)
            dq = deque()

            for i in range(j, n + 1):
                p = i - 1
                if prev_dp[p] < INF:
                    line = (-pref_cost[p], prev_dp[p])
                    while len(dq) >= 2 and is_redundant(dq[-2], dq[-1], line):
                        dq.pop()
                    dq.append(line)

                if dq:
                    x = pref_nums[i] + k * j
                    while len(dq) >= 2:
                        m1, b1 = dq[0]
                        m2, b2 = dq[1]
                        if m1 * x + b1 >= m2 * x + b2:
                            dq.popleft()
                        else:
                            break
                    m, b = dq[0]
                    curr_dp[i] = m * x + b + pref_cost[i] * x

            prev_dp = curr_dp
            if prev_dp[n] < ans:
                ans = prev_dp[n]

        return ans

