class Solution:
    def isHappy(self, n: int) -> bool:
        while n!=1 and n!=4:
            sum=0
            y=0
            while n:
                sum=n%10
                y+=sum**2
                n//=10
            n=y
        if n==1:
            return True
        else:
            return False
        