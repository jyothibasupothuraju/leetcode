class Solution(object):
    def arraySign(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        p=nums[0]
        for i in range(1,len(nums)):
            p=p*nums[i]
        if p>0:
            return 1
        elif p<0:
            return -1
        else:
            return 0        
