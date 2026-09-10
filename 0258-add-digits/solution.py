class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        temp=str(num)
        i=num
        
        while len(temp)!=1:
            a=0
            while i>0:
                q=i%10
                a=a+q
                i=i//10
            temp=str(a)
            i=a
        return int(temp)
            
        
