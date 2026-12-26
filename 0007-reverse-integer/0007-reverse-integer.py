class Solution:
    def reverse(self, x: int) -> int:
        s=chr(x)
        num =0
        for i in range(len(s)):
            k = x%10
            num += k*10

        return num

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna