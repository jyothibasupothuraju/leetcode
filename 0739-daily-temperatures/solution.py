class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        a=[0]*len(temperatures)
        stack=[]
        for i in range(len(temperatures)):
            while len(stack)>0 and temperatures[i]>temperatures[stack[-1]]:
                prev=stack.pop()
                a[prev]=i-prev
            stack.append(i)
               
        return a
           
        
