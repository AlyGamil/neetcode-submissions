class Solution:

    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        l = 0
        counter = {}
        max_freq = 0
        for r in range(len(s)):
            counter[s[r]] = 1 + counter.get(s[r], 0)
            max_freq = max(max_freq, counter[s[r]])
            while r - l + 1 - max_freq > k:
                counter[s[l]] -= 1
                l += 1

            longest = max(r - l + 1, longest)

        return longest
