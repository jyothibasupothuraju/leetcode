class Solution:
    def minSubArrayLen(self, k: int, l: list[int]) -> int:
        m = len(l) + 1              
        i, s = 0, 0
        for j in range(len(l)):
            s = s + l[j]            
            while s >= k:           
                m = min(m, j - i + 1)
                s = s - l[i]
                i = i + 1
        if m == len(l) + 1:
            return 0
        return m

