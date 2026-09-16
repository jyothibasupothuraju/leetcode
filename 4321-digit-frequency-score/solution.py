class Solution(object):
    def digitFrequencyScore(self, n):
        """
        :type n: int
        :rtype: int
        """
        sum=0
        b=[]
        x=list(map(int,str(n)))
        for i in range(0,len(x)):
            if x[i] in b:
                continue
            else:
                c=x.count(x[i])
                y=x[i]*c
                sum=sum+y
                b.append(x[i])
        return sum
