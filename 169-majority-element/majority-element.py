class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq={}
        for i in nums:
            if i not in freq:
                freq[i]=1
            else:
                freq[i]+=1
            if freq[i]>len(nums)//2:
                return i
        '''
        max=0
        maj=0
        for i in freq:
            if freq[i]>max:
                max=freq[i]
                maj=i
        return maj'''
        majelem=None
        count=0
        for num in nums:
            if count==0:
                majelem=num
            if num==majelem:
                count+=1
            else:
                count-=1


        