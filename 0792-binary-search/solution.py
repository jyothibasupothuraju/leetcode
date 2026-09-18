class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        '''for i in range(0,len(nums)):
            if nums[i]==target:
                return i
        return -1'''
       
        l,u=0,len(nums)-1
        while l<=u:
            m=(l+u)//2
            if nums[m]==target:
                return m
            elif nums[m]<target:
                l=m+1
            elif nums[m]>target:
                u=m-1

        return -1

            
           
