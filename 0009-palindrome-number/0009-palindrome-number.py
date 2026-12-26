class Solution:
    def isPalindrome(self, x: int) -> bool:
        palindrom = 0
        o=x
        while x>0:
           
            palindrom = palindrom *10 +x%10
            x//=10
        if palindrom == o:
            return True
        else:
            return False            

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna