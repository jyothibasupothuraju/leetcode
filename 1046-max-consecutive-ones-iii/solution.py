class Solution:
    def longestOnes(self, l: list[int], k: int) -> int:
        i,j,m=0,0,0
        while j<len(l):
            while j<len(l) and l[j]==0 and k>0:
                k=k-1
                j=j+1
            if j<len(l) and l[j]==1:
                j=j+1
            else:
                m=max(m,len(l[i:j]))
                if i==j:
                    i=i+1
                    j=j+1
                elif l[i]!=0:
                    i=i+1
                else:
                    k=k+1
                    i=i+1
        m=max(m,len(l[i:j]))
        return m
