class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        temp=n
        add=0
        mul=1
        while temp>0:
            q=temp%10
            add=add+q
            mul=mul*q
            temp=temp//10
        result=(mul-add)
        return result
