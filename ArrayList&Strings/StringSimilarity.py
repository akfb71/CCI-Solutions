#given 2 strings determine if one is. a permuation of another
#Assumptions: count of characters matter, 
#Testcase: nonsimilar, similar, with diff char count
#Complexity: O(1) and O(N)
class Solution:
    def checkSimilarity(self, str1, str2):
        if len(str1)!=len(str2):
            return False
        #initializa ASCII hashtable
        letters=[0]*128
        for c in str1:
            letters[ord(c)]+=1
        for c in str2:
            letters[ord(c)]-=1
        return all(letter==0 for letter in letters)
        
if __name__=='__main__':
    str1=input("Enter first string: ")
    str2=input("Enter second string: ")
    solution=Solution()
    result = solution.checkSimilarity(str1, str2)
    print (result)
        
