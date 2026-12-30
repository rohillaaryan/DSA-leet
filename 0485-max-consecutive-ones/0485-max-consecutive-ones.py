class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        c,f=0,0
        for i in nums:
            if i == 1:
                c += 1
            else:
                c = 0
            if c > f:
                f = c
        return f

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna