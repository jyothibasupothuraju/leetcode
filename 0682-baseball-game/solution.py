class Solution:
    def calPoints(self, op: list[str]) -> int:
        l=[]
        s=0
        for i in op:
            if i not in "+CD":
                l.append(int(i))
            elif i=="+":
                s=l[-1]+l[-2]
                l.append(s)
            elif i=="D":
                s=2*l[-1]
                l.append(s)
            elif i=="C":
                l.pop()
        return sum(l)


        
