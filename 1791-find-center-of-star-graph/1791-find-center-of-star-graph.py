class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        ans=0
        l=edges[0][0]
        r=edges[0][1]
        for i in range(1,len(edges)):
                if l in edges[i] or l in edges[i]:
                    ans=l
                elif r in edges[i] or r in edges[i]:
                    ans=r
                else:
                    break
        return ans
