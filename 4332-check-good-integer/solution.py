class Solution(object):
    def checkGoodInteger(self, n):
        """
        :type n: int
        :rtype: bool
        """
        x=list(map(int,str(n)))
        digitsum=sum(x)
        squaresum=0
        for i in range(0,len(x)):
            squaresum=squaresum+(x[i]**2)
        if (squaresum-digitsum)>=50:
            return True
        else:
            return False

        
