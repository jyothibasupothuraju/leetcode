class Solution:
    def isValid(self, s: str) -> bool:
        d={ ')':"(",']':"[",'}':"{"}
        stack=[]
        
        for i in s:
            if i in "({[":
                stack.append(i)
            else:
                if len(stack)>0 and stack[-1]==d[i]:
                    stack.pop()
                else :
                    return False
        return len(stack)==0
        
