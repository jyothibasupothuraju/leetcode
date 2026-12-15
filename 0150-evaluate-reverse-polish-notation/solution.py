class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        for i in tokens:
            if i not in "+-*/":
                   stack.append(int(i))
            else:
                if len(stack)>=2:
                    op2=stack.pop()
                    op1=stack.pop()
                    if i=="+":
                        stack.append(op1+op2)
                    elif i=="-":
                        stack.append(op1-op2)
                    elif i=="*":
                        stack.append(op1*op2)
                    elif i=="/":
                        stack.append(int(op1/op2))
        return stack[-1]
 
        

        
