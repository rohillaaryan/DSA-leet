class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1, d2 = {}, {}
        for ch in s:
            d1[ch] = d1.get(ch, 0) + 1
        for ch in t:
            d2[ch] = d2.get(ch, 0) + 1
        if d1 == d2:
            return True
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna