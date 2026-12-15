class Solution(object):
    def removeStars(self, s):
        """
        :type s: str
        :rtype: str
        """
        l=list(s)
        s=[]
        for i in l:
            if i.isalpha():
                s.append(i)
            elif i=="*":
                s.pop()
        return "".join(s)

        
