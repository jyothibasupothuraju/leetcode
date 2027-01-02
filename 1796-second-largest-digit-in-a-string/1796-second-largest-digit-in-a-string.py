class Solution:
    def secondHighest(self, s: str) -> int:
        b = []
        for i in range(len(s)):
            if s[i].isdigit():
                b.append(s[i])
        distinct = set(b)
        if len(distinct) < 2:
            return -1
        distinct.remove(max(distinct))
        return int(max(distinct))
