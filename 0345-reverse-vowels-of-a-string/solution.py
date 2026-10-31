class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        v="aeiouAEIOU"
        x=list(s)
        i=0
        j=len(x)-1
        while i<j:
            if x[i] not in v:
                i=i+1
            elif x[j] not in v:
                j=j-1
            else:
                x[i],x[j]=x[j],x[i]
                j=j-1
                i=i+1
        return "".join(x) 
        
