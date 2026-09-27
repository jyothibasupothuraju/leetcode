class Solution(object):
    def findIntersectionValues(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        b=[]
        c=0
        z=0
        for i in range(len(nums1)):
            if nums1[i] in nums2:
                c=c+1
        b.append(c)
        for i in range(len(nums2)):
            if nums2[i] in nums1:
                z=z+1
        b.append(z)
        return b
