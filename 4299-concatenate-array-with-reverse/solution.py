class Solution(object):
    def concatWithReverse(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        x=list(nums)
        y=list(nums)
        y.reverse()
        x.extend(y)
        return x
        
