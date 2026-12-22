class Solution:
    def maximumSubarraySum(self, n: list[int], k: int) -> int:
        s=set()
        i,j,m,sum=0,0,0,0
        while j<len(n):
            while n[j] in s or j-i+1>k:
                s.remove(n[i])
                sum=sum-n[i]
                i=i+1
            s.add(n[j])
            sum=sum+n[j]
            if j-i+1==k:
                m=max(m,sum)
            j=j+1
        return m  


