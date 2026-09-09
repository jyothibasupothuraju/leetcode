class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        """
        :type x: int
        :rtype: int
        """
        t=x
        a=0
        while t>0:
            q=t%10
            a=a+q
            t=t//10
        if x%a==0:
            return a
        else:
            return -1

        
