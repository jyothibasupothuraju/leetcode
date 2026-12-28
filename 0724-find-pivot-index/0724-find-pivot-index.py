class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        sum1=0
        sum2=0
        for i in range(len(nums)):
            sum1+=nums[i]
        sum1-=nums[0]
        if sum1==sum2:
            return 0
        for i in range(len(nums)-1):
            sum2+=nums[i]
            sum1-=nums[i+1]
            if sum1==sum2:
                return i+1
        return -1
