class Solution(object):
    def minDays(self, n):
        """
        :type n: int
        :rtype: int
        """
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for score in range(1, n + 1):
            k = 1

            while k * (k + 1) // 2 <= score:
                points = k * (k + 1) // 2

                # First streak: k days
                if score == points:
                    dp[score] = min(dp[score], k)

                # Add another streak: k earning days + 1 skip day
                if score > points:
                    dp[score] = min(dp[score],
                                    dp[score - points] + k + 1)

                k += 1

        return dp[n]
        
