class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = list(set(nums))
        c = float('-inf')
        for i in n:
            if nums.count(i) > c:
                c = nums.count(i)
                f = i
        return f

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna