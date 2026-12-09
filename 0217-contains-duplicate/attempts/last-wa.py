class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
       if nums:
            return False
        n = set(nums)
        return len(nums)>len(n)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna