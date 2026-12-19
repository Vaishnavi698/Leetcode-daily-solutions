class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        for word in words:
            prefix += word
            if len(prefix) == len(s):
                return prefix == s
            if len(prefix) > len(s):
                return False
        return False
