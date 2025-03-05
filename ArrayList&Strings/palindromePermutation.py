#given a string check if it is a permutation of a palindrome
#Assumptions: input may contain space-remoe this, 
class Solution:
    def checkPalindromePermutation(self,str):
        #all letters except one must occur as a multiple of 2
        letters=[0]*128
        str=(str.lower()).replace(" ","")
        uniqueChar=0 if (len(str)%2==1) else 1
        for char in str:
            letters[ord(char)]+=1
        for ct in letters:
            if ct%2==1:
                if uniqueChar:
                    return False
                else:
                    uniqueChar=1
        return True
        
if __name__=="__main__":
    str=input("Enter the string: ")
    solution=Solution()
    result=solution.checkPalindromePermutation(str)
    print(result)
