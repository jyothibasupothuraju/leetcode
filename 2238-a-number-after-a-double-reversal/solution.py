class Solution(object):
    def isSameAfterReversals(self, num):
        """
        :type num: int
        :rtype: bool
        """
        y=x=0
        temp=num
        result=False
        while temp>0:
            q=temp%10
            y=y*10+q
            temp=temp//10
        while y>0:
            q=y%10
            x=x*10+q
            y=y//10
        if num==x:
            return True
        else:
            return result
