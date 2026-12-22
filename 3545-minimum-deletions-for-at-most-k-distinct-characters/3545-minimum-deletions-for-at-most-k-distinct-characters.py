from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Count the frequency of each character in the string
        freq = Counter(s)
        
        # If distinct characters are already <= k, no deletions needed
        if len(freq) <= k:
            return 0
            
        # Sort frequencies in ascending order and sum the smallest (len(freq) - k) values
        sorted_freqs = sorted(freq.values())
        return sum(sorted_freqs[:-k])
