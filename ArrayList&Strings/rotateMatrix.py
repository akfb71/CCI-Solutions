#Rotate Matrix - Given an image represented by an NxN matrix, where each pixel in the image is 4
#bytes, write a method to rotate the image by 90 degrees. Can you do this in place?
#Assumption: rotate anticlockwise, pixels in form of int now, inplace rotation
import math
class Solution:
    def rotateMatrix(self, n,matrix):
        if n==0 or n==1:
            return matrix
        temp=[0]*n
        for layer in range(n//2):
            first,last=layer,n-layer-1
            #rotate layer
            for i in range(first,last):
                offset=i-first
                top=matrix[first][i]
                matrix[first][i]=matrix[i][last]
                matrix[i][last]=matrix[last][last-offset]
                matrix[last][last-offset]=matrix[last-offset][first]
                matrix[last-offset][first]=top
        return matrix
            
if __name__=="__main__":
    N=int(input("Enter N for NxN matrix: "))
    matrix = [list(map(int,input().split())) for _ in range(N)]
    solution=Solution()
    result=solution.rotateMatrix(N,matrix)
    print(result)
