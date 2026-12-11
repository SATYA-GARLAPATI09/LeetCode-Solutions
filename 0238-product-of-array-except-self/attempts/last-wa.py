class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans=[1]*n #[1,1,1,1]

        left_product =1
        for i in range(n):#[1,1,2,6]
            ans[i]=left_product 
            left_product * = nums[i]

        right_product =1 #[24,12,8,6]
        for j in range(n-1,-1,-1):
            ans[i] *= right_product
            right_product *=nums[i] 

        return ans        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna