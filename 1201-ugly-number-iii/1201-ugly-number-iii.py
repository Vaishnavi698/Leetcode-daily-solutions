import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x // math.gcd(x, y) * y

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count_ugly(x: int) -> int:
            return (
                (x // a)
                + (x // b)
                + (x // c)
                - (x // ab)
                - (x // bc)
                - (x // ac)
                + (x // abc)
            )

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if count_ugly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1

        return lo
