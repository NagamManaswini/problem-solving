class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        y=len(nums)
        '''
        z=0
        p=0

        for i in range(len(nums)):
            p+=nums[i]
        z=(y*(y+1))//2
        return z-p'''
        for i in range(y):
            y=y^i^nums[i]
        return y




        