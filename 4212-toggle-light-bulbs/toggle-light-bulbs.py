class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        x={}
        z=[]
        for i in bulbs:
            if i not in x:
                x[i]=1
            else:
                x[i]+=1
            
        for i in x:
            if x[i]%2==1:
                z.append(i)
        return sorted(z)


        