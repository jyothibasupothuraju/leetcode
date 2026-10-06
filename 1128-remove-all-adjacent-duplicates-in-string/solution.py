class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        s.lower()
        st=[]
        for ch in s:
            if st and st[-1]==ch:
                st.pop()
            else:
                st.append(ch)
        return "".join(st)        
