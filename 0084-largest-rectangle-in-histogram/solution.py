
class Solution:
    def largestRectangleArea(self, h: list[int]) -> int:
        n=len(h)
        s=[]
        right=[0]*n
        for i in range(n-1,-1,-1):
            while len(s)>0 and h[i]<=h[s[-1]]:
                s.pop()
            if len(s)==0:
                right[i]=n
            else:
                right[i]=s[-1]
            s.append(i)
        s.clear()
        left=[0]*n
        for i in range(n):
            while len(s)>0 and h[i]<=h[s[-1]]:
                s.pop()
            if len(s)==0:
                left[i]=-1
            else:
                left[i]=s[-1]
            s.append(i)
        ans=0
        for i in range(n):
            curr=h[i]*(right[i]-left[i]-1)
            ans=max(ans,curr)
        return ans

        
