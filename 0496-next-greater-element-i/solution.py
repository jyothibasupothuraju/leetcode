class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        def next(n):
            x=nums2.index(n)
            for j in range(x+1,len(nums2)):
                if n<nums2[j]:
                    return nums2[j]
                    break
            return -1
        a=[-1]*len(nums1)
        for i in range(len(nums1)):
            a[i]=next(nums1[i])
        return a

