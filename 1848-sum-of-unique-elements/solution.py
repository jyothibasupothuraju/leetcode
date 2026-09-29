class Solution(object):
    def sumOfUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        b=[]
        x=list(set(nums))
        for i in range(len(x)):
            y=nums.count(x[i])
            if y==1:
                b.append(x[i])
        return sum(b)
            

        
