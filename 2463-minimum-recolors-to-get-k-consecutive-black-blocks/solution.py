class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
         
        w = 0
        for i in range(k):
            if blocks[i] == 'W':
                w = w + 1

        best = w

        for i in range(k, len(blocks)):
            if blocks[i] == 'W':
                w = w + 1
            if blocks[i - k] == 'W':
                w = w - 1
            best = min(best, w)
        return best       
