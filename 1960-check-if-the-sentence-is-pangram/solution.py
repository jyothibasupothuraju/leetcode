class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        c=0
        for i in range(97,123):
            if chr(i) in sentence:
                c=c+1
        if c==26:
            return True
        else :
            return False

        
