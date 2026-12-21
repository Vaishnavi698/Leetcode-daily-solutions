from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def get_possible_lengths(s: str, idx: int):
            """Yields (next_index, parsed_length) for consecutive digits starting at idx."""
            val = 0
            for k in range(idx, min(idx + 3, len(s))):
                if s[k].isdigit():
                    val = val * 10 + int(s[k])
                    yield k + 1, val
                else:
                    break

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            """
            i: current index in s1
            j: current index in s2
            diff: length offset (positive means s1 is ahead of s2 by `diff` wildcard characters;
                  negative means s2 is ahead of s1 by `-diff` wildcard characters)
            """
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1[i] is a digit -> expand all possible number splits and add to diff
            if i < n1 and s1[i].isdigit():
                for next_i, num in get_possible_lengths(s1, i):
                    if dfs(next_i, j, diff + num):
                        return True
                return False

            # Case 2: s2[j] is a digit -> expand all possible number splits and subtract from diff
            if j < n2 and s2[j].isdigit():
                for next_j, num in get_possible_lengths(s2, j):
                    if dfs(i, next_j, diff - num):
                        return True
                return False

            # Case 3: Both pointers are at letters (or end of string)
            if diff > 0:
                # s1 has wildcard characters pending; match one against s2[j]
                return j < n2 and dfs(i, j + 1, diff - 1)
            elif diff < 0:
                # s2 has wildcard characters pending; match one against s1[i]
                return i < n1 and dfs(i + 1, j, diff + 1)
            else:
                # diff == 0: both characters must match directly
                return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)
