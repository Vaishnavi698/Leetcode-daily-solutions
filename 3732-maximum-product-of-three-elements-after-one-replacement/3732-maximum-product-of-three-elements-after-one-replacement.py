class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        limit = 10**5
        
        # Option 1: Product of the two largest numbers * 10^5
        prod1 = nums[-1] * nums[-2]
        
        # Option 2: Product of the two smallest (most negative) numbers * 10^5
        prod2 = nums[0] * nums[1]
        
        # Option 3: Product of the largest and smallest number * (-10^5)
        # (Handled cleanly by taking the absolute value of the best pair)
        max_pair = max(abs(prod1), abs(prod2), abs(nums[0] * nums[-1]))
        
        return max_pair * limit
