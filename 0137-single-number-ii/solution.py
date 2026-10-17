class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen_once = 0
        seen_twice = 0
    
        for num in nums:
       
            seen_once = (seen_once ^ num) & ~seen_twice
        
            seen_twice = (seen_twice ^ num) & ~seen_once
        
        return seen_once
