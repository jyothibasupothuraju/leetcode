class Solution(object):
    def validDigit(self, n, x):
        """
        :type n: int
        :type x: int
        :rtype: bool
        """
        y=list(map(int,str(n)))
        if x in y:
            if x!=y[0]:
                return True
            else:
                return False
        else:
            return False
        
