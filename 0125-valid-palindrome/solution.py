class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        x=s.lower()
        a=""
        for i in range(len(x)):
            if x[i].isalnum():
                a=a+x[i]
        b=a[::-1]
        if a==b:
            return True
        else:
            return False

        
