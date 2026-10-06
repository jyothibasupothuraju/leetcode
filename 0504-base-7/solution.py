class Solution(object):
    def convertToBase7(self, num):
        """
        :type num: int
        :rtype: str
        """
        if num==0:
            return "0"
        else:
            nums=abs(num)
            r=[]
            while nums>0:
                r.append(str(nums%7))
                nums=nums//7
            res="".join(reversed(r))
            if num>=1:
                return res
            else:
                return ("-"+res)
        
