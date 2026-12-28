class Solution:
    def hammingWeight(self, n: int) -> int:
        z=bin(n)[2:]
        count=0
        for i in z:
            if i=="1":
                count+=1
        return count
        