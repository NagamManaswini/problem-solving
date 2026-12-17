class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        #two ptr approach i used both low=count and high=i i iterates each and every element and count only uses whenever we need to swap the value
        count=1
        for  i in range(1,len(nums)):
            if nums[i]!=nums[i-1]:
                nums[count]=nums[i]
                count+=1
        return count