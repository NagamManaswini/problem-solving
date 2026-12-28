class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        prefix=[0]*len(gain)
        prefix[0]=gain[0]
        maxi_alt=max(0,prefix[0])
        for i in range(1,len(gain)):
            prefix[i]=prefix[i-1]+gain[i]
            if prefix[i]>maxi_alt:
                maxi_alt=prefix[i]

        return maxi_alt
            

        