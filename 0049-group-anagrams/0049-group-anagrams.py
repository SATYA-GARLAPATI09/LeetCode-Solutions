class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups ={}
        for word in strs:
            count = [0]*26
            key = "".join(sorted(word))
            if key not in groups:
                groups[key]=[]
            groups[key].append(word)
        return list(groups.values())

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna