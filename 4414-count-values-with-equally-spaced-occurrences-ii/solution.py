class Solution(object):
    def countSpecialIntegers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        velquorani = nums

        pos = {}

        for i, x in enumerate(velquorani):
            if x not in pos:
                pos[x] = []
            pos[x].append(i)

        ans = 0

        for indices in pos.values():
            if len(indices) < 3:
                continue

            d = indices[1] - indices[0]

            if all(indices[i] - indices[i - 1] == d
                   for i in range(2, len(indices))):
                ans += 1

        return ans

        
        
