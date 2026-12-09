class Solution(object):
    def maxVowels(self, s, k):
        cnt = 0

        for i in range(k):
            if s[i] in 'aeiou':
                cnt += 1

        maxcnt = cnt

        for i in range(k, len(s)):
            if s[i] in 'aeiou':
                cnt += 1

            if s[i-k] in 'aeiou':
                cnt -= 1

            maxcnt = max(cnt, maxcnt)

        return maxcnt