#Zero Matrix: Write an algorithm such that if an element in an MxN matrix is 0, its entire row and column are set to 0
#Assumptions: only once zerofy  a row or col
import math
class Solution:
    def zerofyMatrix(self,m,n,matrix):
        zeroRows=[]
        zeroCols=[]
        for row in range(m):
            for col in range(n):
                if matrix[row][col]==0:
                    zeroRows.append(row)
                    zeroCols.append(col)
        for i in zeroRows:
            matrix[i]=[0 for _ in range(n)]
        matrix=[list(x) for x in zip(*matrix)]
        for j in zeroCols:
            matrix[j]=[0 for _ in range(m)]
        matrix=list(list(x) for x in zip(*matrix))
        return matrix
    
if __name__=="__main__":
    M=int(input("Enter M for MxN matrix: "))
    N=int(input("Enter N for MxN matrix: "))
    matrix = [list(map(int,input().split())) for _ in range(M)]
    solution=Solution()
    result=solution.zerofyMatrix(M,N,matrix)
    print(result)
