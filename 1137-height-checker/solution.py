class Solution:
    def heightChecker(self, h: list[int]) -> int:
        e=h.copy()
        e.sort()
        c=0
        for i in range(len(e)):
            if h[i]!=e[i]:
                c=c+1
        return c
        
