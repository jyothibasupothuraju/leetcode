class Solution(object):
    def makeGood(self, s):
        """
        :type s: str
        :rtype: str
        """
        st=[]
        for ch in s:
            if st and st[-1] !=ch and st[-1].lower()==ch.lower():
                st.pop()
            else:
                st.append(ch)
        return "".join(st)
        
        
