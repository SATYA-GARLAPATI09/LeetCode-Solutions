class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq =[]
        unique_ele =list(set(nums))
        for num in unique_ele:
            freq.append((nums.count(num),num))

        freq.sort(reverse = True)
        return [freq[i][1] for i in range(k)]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna