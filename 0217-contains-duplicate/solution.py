class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        result=False
        x=set(nums)
        n1=len(nums)
        n2=len(x)
        if n1!=n2:
            result=True
        return result 

        
