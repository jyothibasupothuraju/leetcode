class Solution(object):
    def selfDividingNumbers(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: List[int]
        """
        result=[]
        for i in range(left,right+1):
            f=True
            temp=i
            while temp>0:
                q=temp%10
                if(q==0 or i%q!=0):
                    f=False
                    break
                temp=temp//10
            if f==True:
                result.append(i)

        return result
        
