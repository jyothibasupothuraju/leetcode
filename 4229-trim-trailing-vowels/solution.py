class Solution(object):
    def trimTrailingVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        vowel=['a','e','i','o','u']
        
        while len(s)>0:
            if s[-1] in vowel:
                s=s[:-1]
            else:
                break
            
        return s

        
