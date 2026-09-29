class Solution(object):
    def countWords(self, words1, words2):
        """
        :type words1: List[str]
        :type words2: List[str]
        :rtype: int
        """
        c=0
        x=len(words1)
        y=len(words2)
        if x>=y:
            for i in range(x):
                if words1.count(words1[i])==1 and words2.count(words1[i])==1:
                    c=c+1
        else:
            for i in range(y):
                if words2.count(words2[i])==1 and words1.count(words2[i])==1:
                    c=c+1

        return c




        
