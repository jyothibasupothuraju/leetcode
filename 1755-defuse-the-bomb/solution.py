class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        n = len(code)
        res = []
        for i in range(n):
            s = 0
            if k > 0:
                for j in range(i + 1, i + k + 1):
                    s = s + code[j % n]
            elif k < 0:
                for j in range(i + k, i):
                    s = s + code[j % n]
            res.append(s)
        return res       
        
