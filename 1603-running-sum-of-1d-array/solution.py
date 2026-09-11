class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        a=[]
        sum=0
        for i in range(0,len(nums)):
            sum=sum+nums[i]
            a.insert(i,sum)
        return a
        
