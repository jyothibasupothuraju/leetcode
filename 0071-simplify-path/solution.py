class Solution:
    def simplifyPath(self, path: str) -> str:
        r=[]
        p=path.split("/")
        for i in p:
            if i=="." or i=="":
                continue
            elif i=="..":
                if len(r)>0:
                    r.pop()
            else:
                r.append(i)
        return "/"+"/".join(r)


