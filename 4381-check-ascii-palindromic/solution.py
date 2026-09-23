class Solution(object):
    def isPalindromic(self, s):
        """
        :type s: str
        :rtype: bool
        """
        y=""
        for i in range(len(s)):
            x=str(format(ord(s[i]),'08b'))
            y=y+x
        z=y[::-1]
        if z==y:
            return True
        else:
            return False
