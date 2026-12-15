class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        x=[]
        y=[]

        for i in s:
            if i.isalpha():
                x.append(i)
            elif i=="#" and len(x)>0:
                x.pop()
        for i in t:
            if i.isalpha():
                y.append(i)
            elif i=="#" and len(y)>0:
                y.pop()
        if x==y:
            return True
        
        else:
            return False
