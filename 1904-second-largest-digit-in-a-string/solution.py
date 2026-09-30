class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        b = []
        for i in range(len(s)):
            if s[i].isdigit():
                b.append(s[i])
        distinct = set(b)
        if len(distinct) < 2:
            return -1
        distinct.remove(max(distinct))
        return int(max(distinct))

        
