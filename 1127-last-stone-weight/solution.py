class Solution(object):
    def lastStoneWeight(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        while len(stones)>1:
            x=max(stones)
            w=stones.index(x)
            q=stones.pop(w)
            y=max(stones)
            w=stones.index(y)
            q=stones.pop(w)
            if x!=y:
                stones.append(x-y)
        if len(stones)==0:return 0
        else:return stones[0]

        
