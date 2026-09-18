class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        """max_wealth = 0
        for row in accounts:
            wealth = sum(row)
            if wealth > max_wealth:
                max_wealth = wealth
        return max_wealth"""
        max=0
        s=0
        for i in range(0,len(accounts)):
            s=sum(accounts[i])
            if s>max:
                max=s
        return max

