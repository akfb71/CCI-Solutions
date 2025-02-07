#String compression: compress usig numbers if it doesnt reduce len return original
#Assumptions: Treat lower and uppercase as different chars
#Complexity: O(N)
#Testcases: aabcccccaaa -> a2b1c5a3, abb->abb, abcd->abcd, b->b, empty string
class Solution:
    def compressString(self,string):
        n=len(string)
        if n==0 or n==1:
            return string
        newStr=""
        i=0
        count=1
        for i in range(n):
            if i+1<len(string) and string[i+1]==string[i]:
                count+=1
            else:
                newStr+=string[i]+str(count)
                count=1
        if len(newStr)>=n:
            return string
        return newStr
        
    
if __name__=="__main__":
    string=input("Enter the string: ")
    solution=Solution()
    result = solution.compressString(string)
    print(result)
