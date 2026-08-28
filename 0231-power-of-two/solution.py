class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
         
         if n<=0:
             return False
         x=math.log2(n)
         x=round(x)
         if (2**x)==n:
             return True
         else:
             return False
        
