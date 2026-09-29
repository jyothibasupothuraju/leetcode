class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        x=list(nums)
        y=[]
        for i in range(len(x)):
            y.append(x[i]**2)
        y.sort()
        return y
