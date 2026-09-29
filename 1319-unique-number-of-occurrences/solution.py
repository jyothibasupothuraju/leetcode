class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        b=[]
        x=list(set(arr))
        for i in range(len(x)):
            y=arr.count(x[i])
            if y not in b:
                b.append(y)
            else:
                return False
        return True
                

        
