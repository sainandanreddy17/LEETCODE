class Solution(object):
    def lengthOfLongestSubstring(self, s):
        left = 0
        longest = 0
        d = {}

        for right in range(len(s)):
            d[s[right]] = d.get(s[right], 0) + 1

            while d[s[right]] > 1:
                d[s[left]] -= 1
                left += 1

            longest = max(longest, right - left + 1)

        return longest