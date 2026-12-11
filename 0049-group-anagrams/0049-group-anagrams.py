class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups ={}
        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word not in groups:
                groups[sorted_word]=[]
            groups[sorted_word].append(word)
        return list(groups.values())

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna