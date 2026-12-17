class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        curr=0
        maxi=0
        for i in range(len(nums)):
            if nums[i]==1:
                curr+=1
                maxi=max(curr,maxi)
            else:
                curr=0
        return maxi
            