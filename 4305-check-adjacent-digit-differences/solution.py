class Solution(object):
    def isAdjacentDiffAtMostTwo(self, s):
        """
        :type s: str
        :rtype: bool
        """
        x = list(map(int, str(s)))
        for i in range(0, len(x) - 1):
            diff = abs(x[i] - x[i + 1])
            if diff > 2:
                return False
        return True


                
