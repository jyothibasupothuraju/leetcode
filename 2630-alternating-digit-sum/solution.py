class Solution(object):
    def alternateDigitSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        x=list(map(int,str(n)))
        y=len(x)
        add=0
        sub=0
        for i in range(0,y,2):
            add=add+x[i]
        for i in range(1,y,2):
            sub=sub+x[i]
        result=add-sub
        return result
