class Solution(object):
    def findSpecialInteger(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        c=0
        for i in range(0,len(arr)):
            c=arr.count(arr[i])
            if c>(len(arr)*0.25):
                return arr[i]

        
