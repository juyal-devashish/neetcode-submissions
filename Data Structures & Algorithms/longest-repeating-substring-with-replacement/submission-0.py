class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        left = 0
        right = 0
        maxlen = 0
        maxfreq = 0
        hasht = {}

        while right < n:
            hasht[s[right]] = hasht.get(s[right], 0) + 1
            maxfreq = max(maxfreq, hasht[s[right]])

            while (right - left + 1) - maxfreq > k:   
                hasht[s[left]] -= 1
                left += 1

            maxlen = max(maxlen, right - left + 1)
            right += 1

        return maxlen