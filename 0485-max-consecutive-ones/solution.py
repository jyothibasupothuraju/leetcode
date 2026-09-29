class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        c=0
        max=c
        for i in range(len(nums)):
            if nums[i]==1:
                c=c+1
                if max<c:
                    max=c
            else:
                c=0
        return max
        
