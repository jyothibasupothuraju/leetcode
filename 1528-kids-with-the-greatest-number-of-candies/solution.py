class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        a=[]
        for i in range(0,len(candies)):
            sum=0
            sum=candies[i]+extraCandies
            if sum>=max(candies):
                a.insert(i,True)
            else:
                a.insert(i,False)
        return a

        
