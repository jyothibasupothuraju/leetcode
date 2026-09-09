class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n==0:
            return 0
        elif n==1:
            return 1
        temp,a,b=0,0,1
        for i in range(2,n+1):
            temp=a+b
            a=b
            b=temp
        return b
