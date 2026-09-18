class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        if len(nums)==1:
            pass
        for i in range(0,len(nums)):
            if nums[i]==0:
                nums.append(nums[i])
                nums.remove(nums[i])

