class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        x=list(s.split())
        y=x[(len(x)-1)]
        z=len(y)
        return z
       
