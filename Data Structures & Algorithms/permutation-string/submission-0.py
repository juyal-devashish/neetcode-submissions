class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hashs1 = {}
        hashs2 = {}

        for c in s1:
            hashs1[c] = hashs1.get(c, 0) + 1

        left = 0
        right = 0
        targn = len(s1)
        n = len(s2)

        while right < n:
            hashs2[s2[right]] = hashs2.get(s2[right], 0) + 1   # add right

            if right - left + 1 > targn:                       # too long: drop left
                hashs2[s2[left]] -= 1
                if hashs2[s2[left]] == 0:
                    del hashs2[s2[left]]
                left += 1

            if hashs1 == hashs2:                               # same letters?
                return True

            right += 1

        return False