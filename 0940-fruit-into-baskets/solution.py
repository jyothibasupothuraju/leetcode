class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        d = {}
        i = 0
        best = 0
        for j in range(len(fruits)):
            if fruits[j] in d:
                d[fruits[j]] = d[fruits[j]] + 1
            else:
                d[fruits[j]] = 1

            while len(d) > 2:
                d[fruits[i]] = d[fruits[i]] - 1
                if d[fruits[i]] == 0:
                    del d[fruits[i]]
                i = i + 1

            best = max(best, j - i + 1)
        return best      
