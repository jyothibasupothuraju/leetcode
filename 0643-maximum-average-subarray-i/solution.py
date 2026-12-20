class Solution:
    def findMaxAverage(self, n: list[int], k: int) -> float:
        s = 0
        for i in range(k):
            s = s + n[i]
        m = s / k              
        for i in range(k, len(n)):
            s = s + n[i] - n[i - k]
            a = s / k
            m = max(m, a)
        return m
        

        
