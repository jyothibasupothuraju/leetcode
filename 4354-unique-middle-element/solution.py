class Solution(object):
    def isMiddleElementUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        if len(nums)%2==0:
            return False
        else:
            x=round(nums.count(nums[(len(nums)/2)]))
            if x==1:
                return True
            else:
                return False
        
