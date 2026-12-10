class Solution:
    def isValid(self, s: str) -> bool:
        stack =[]
        pairs = {
            ")":"(" ,"]":"[","}":"{"
        }
        for ch in s :
            if ch in "{[(":
                stack.append(ch)
            elif ch in pairs:

                if not stack or stack.pop() != pairs[ch]:
                    return False 
        return len(stack) ==0

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna