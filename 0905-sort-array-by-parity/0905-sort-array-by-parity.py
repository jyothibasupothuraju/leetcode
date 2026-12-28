class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        if len(nums)==1 and  nums[0]==0:
            return nums
        r=[]
        for i in nums:
            if i%2==0:
                r.insert(0,i)
            else:
                r.append(i)
        return r
        