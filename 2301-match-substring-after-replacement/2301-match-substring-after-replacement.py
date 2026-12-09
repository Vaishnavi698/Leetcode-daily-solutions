class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # Map each old character to a set of allowed new characters
        allowed = {char: {char} for char in sub}
        for old_c, new_c in mappings:
            if old_c in allowed:
                allowed[old_c].add(new_c)
                
        n, m = len(s), len(sub)
        
        # Check every possible starting position in s
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if s[i + j] not in allowed[sub[j]]:
                    match = False
                    break
            if match:
                return True
                
        return False
