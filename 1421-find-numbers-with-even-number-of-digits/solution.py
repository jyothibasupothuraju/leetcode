class Solution(object):
    def findNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=0
        x=len(nums)
        for i in range(0,x):
            n=len(str(nums[i]))
            if n%2==0:
                count=count+1
        return count
           

    
        
