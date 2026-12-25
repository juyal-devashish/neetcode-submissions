class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        left=0
        right=0
        seen = set()
        best = 0

        while right<n:
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            best = max(best, right - left + 1)
            right += 1

        return best

