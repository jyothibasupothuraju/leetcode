class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """
        d=0
        b=0
        for i in s:
            if i=="(":
                d=d+1
                b=max(d,b)
            elif i==")":
                d=d-1
        return b


