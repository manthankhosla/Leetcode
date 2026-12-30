class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)
        ans = [1] * n

        # Step 1: Calculate prefix products
        prefix = 1
      
        for i in range(n):
            ans[i] = prefix
            prefix = prefix * nums[i]

        # Step 2: Calculate suffix products
        suffix = 1

        for i in range(n - 1, -1, -1):
            ans[i] = ans[i] * suffix
            suffix = suffix * nums[i]

        return ans