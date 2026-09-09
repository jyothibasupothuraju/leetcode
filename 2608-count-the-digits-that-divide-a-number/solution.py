class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        count=0
        temp=num
        while temp>0:
            x=temp%10
            if num%x==0:
                count=count+1
            temp=temp//10
        return count
        
        
