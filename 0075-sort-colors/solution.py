class Solution:
    def sortColors(self, n: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(n)):
            f=0
            for j in range(len(n)-1-i):

                if n[j]>n[j+1]:
                    n[j],n[j+1]=n[j+1],n[j]
                    
        
