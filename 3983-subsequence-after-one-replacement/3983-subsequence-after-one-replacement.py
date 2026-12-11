class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        i0 = 0  # matched count with 0 replacements
        i1 = 0  # matched count with at most 1 replacement

        for ch in t:
            nxt_i1 = i1
            if i0 < n:
                nxt_i1 = max(nxt_i1, i0 + 1)
            if i1 < n and ch == s[i1]:
                nxt_i1 = max(nxt_i1, i1 + 1)
            if i0 < n and ch == s[i0]:
                i0 += 1
            i1 = nxt_i1

        return i1 == n
