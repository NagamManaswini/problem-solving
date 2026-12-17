class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        m=len(accounts)
        n=len(accounts[0])
        maxm=0
        for i in range(m):
            sumn=0
            for j in range(n):
                sumn+=accounts[i][j]
            maxm=max(maxm,sumn)
        return maxm

        