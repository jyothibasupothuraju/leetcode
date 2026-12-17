class Solution:
    def targetIndices(self, n: list[int], target: int) -> list[int]:
        for i in range(1,len(n)):
            j=i-1
            t=n[i]
            while j>=0 and n[j]>t:
                n[j+1]=n[j]
                j=j-1
            n[j+1]=t
        a=[]
        for i in range(len(n)):
            if n[i]==target:
                a.append(i)
        return a

        
