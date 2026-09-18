class Solution(object):
    def sortEvenOdd(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        a,b,c=[],[],[]
        for i in range(0,len(nums),2):
            a.append(nums[i])
        for i in range(1,len(nums),2):
            b.append(nums[i])
        a.sort()
        b.sort(reverse=True)
        for i in range(0,len(nums)//2):
            c.append(a[i])
            c.append(b[i])
        if len(a)>len(b):
            c.append(a[-1])
        return c
