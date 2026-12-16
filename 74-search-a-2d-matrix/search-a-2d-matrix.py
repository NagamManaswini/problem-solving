class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        ''' brute force
        m=len(matrix)
        n=len(matrix[0])
        for i in range(m):
            for j in range(n):
                if matrix[i][j]==target:
                    return True
        return False'''
        m=len(matrix)
        n=len(matrix[0])
        total=m*n
        low=0
        high=total-1
        
        while low<=high:
            mid=(low+high)//2
            row=mid//n
            col=mid%n
            if matrix[row][col]==target:
                return True

            elif matrix[row][col]<target:
                low=mid+1
            else:
                high=mid-1
        return False
            



    
        