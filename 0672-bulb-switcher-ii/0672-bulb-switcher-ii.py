class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # Pressing a button twice cancels out, so only the parity (odd/even) matters.
        # Additionally, the pattern of all n bulbs is completely determined by the first 3 bulbs.
        n = min(n, 3)
        
        if presses == 0:
            return 1
        if n == 1:
            return 2
        if n == 2:
            return 3 if presses == 1 else 4
        
        # For n >= 3:
        if presses == 1:
            return 4
        if presses == 2:
            return 7
        return 8
