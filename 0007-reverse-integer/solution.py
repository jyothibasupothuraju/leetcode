class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        
        r=0
        temp=x
        if temp<0:
            temp=temp*-1
        while temp>0:
            q=temp%10
            r=r*10+q
            temp=temp//10
        if r<-2**31 or r>2**31 -1:
            return 0
        elif x<0:
            return -r
        else:
            return r
            
