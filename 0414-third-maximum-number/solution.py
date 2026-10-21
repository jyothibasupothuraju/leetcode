class Solution(object):
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        x=list(set(nums))
        if len(x)<=2:
            return max(nums)
        else:
            x.sort()
            return x[-3]

        
