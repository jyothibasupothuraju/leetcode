class Solution(object):
    def vowelConsonantScore(self, s):
        """
        :type s: str
        :rtype: int
        """
        v=0
        c=0
        for i in range(len(s)):
            if s[i].isalpha():
                if s[i] in 'aeiouAEIOU':
                    v=v+1
                else:
                    c=c+1
        if c>0:
            return (v//c)
        else:
            return 0
        
