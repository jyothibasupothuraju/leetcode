class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        j = 0
        m = 0
        while j < len(s):
            sub = s[i:j+1]
            if len(sub) == len(set(sub)):
                m = max(m, len(sub))
                j = j + 1
            else:
                i = i + 1
        return m


