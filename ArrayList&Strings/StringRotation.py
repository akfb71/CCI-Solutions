#String rotation - given 2 strings, s1,s2 check if s2 is rotation of s1 using only onecall to isSubString (this function checks if s2 substring of s1)
class Solution:
    def isSubString(self,str1,str2):
        return str2 in str1
    def isRotation(self,str1,str2):
        #find some point where to divide and check for either substrings
        for i in range(1,len(str2)-1):
            if self.isSubString(str1,str2[:i]) and self.isSubString(str1,str2[i:]):
                return True
        return False
if __name__=="__main__":
    str1=input("Enter string1:")
    str2=input("Enter string2:")
    solution=Solution()
    result=solution.isRotation(str1, str2)
    print(result)
