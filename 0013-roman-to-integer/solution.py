class Solution:
    def romanToInt(self, s: str) -> int:
        total=0
        for i in range(len(s)):
            current=0
            nex=0
            if s[i]=="I":
                current=1
            elif s[i]=="V":
                current=5
            elif s[i]=="X":
                current=10
            elif s[i]=="L":
                current=50
            elif s[i]=="C":
                current=100
            elif s[i]=="D":
                current=500
            elif s[i]=="M":
                current=1000
            if i+1<len(s):      
                if s[i+1]=="I":
                    nex=1
                elif s[i+1]=="V":
                    nex=5
                elif s[i+1]=="X":
                    nex=10
                elif s[i+1]=="L":
                    nex=50
                elif s[i+1]=="C":
                    nex=100
                elif s[i+1]=="D":
                    nex=500
                elif s[i+1]=="M":
                    nex=1000
            if nex>current:
                total=total-current  
            else:
                total=total+current
        return total
