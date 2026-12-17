class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        '''
        x=nums[0]
        for i in range(1,len(nums)):
            x=x^nums[i]
        return x'''

        freq={}
        for i in nums:
            if i not in freq:
                freq[i]=1
            else:
                freq[i]+=1
        for i in freq:
            if freq[i]==1:
                return i