class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        l = sorted(set(arr))
        rank = {}
        for i in range(len(l)):
            rank[l[i]] = i + 1
        r = []
        for x in arr:
            r.append(rank[x])
        return r
