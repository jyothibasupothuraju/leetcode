class Solution(object):
    def truncateSentence(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        x=list(s.split(" "))
        while len(x)>k:
            y=x.pop(k)
        return " ".join(x)
        
