class Solution(object):
    def largestInteger(self, n, s):
        """
        :type n: int
        :type s: int
        :rtype: int
        """
        if s == 0:
            return 0
        if s > 9 * n:
            return -1
        
        nines = s // 9
        remainder = s % 9
        
        if remainder == 0:
            digits = "9" * nines
        else:
            digits = "9" * nines + str(remainder)
        
        digits = digits + "0" * (n - len(digits))
        
        return int(digits)
