#Something wrong in undertanding 
#One Away - 3 kinds of edits possible, insert replace or remove. Given 2 strings check if they are 0/1 edit away
# Testcases - pale, pie -> true pales, pale -> true pale, bale -> true pale, bake -> false
class Solution:
    def checkOneAway(self, str1,str2):
        letters=[0]*128
        for ch in str1:
            letters[ord(ch)]+=1
        for ch in str2:
            letters[ord(ch)]-=1
        diff1,diff2=0,0
        for l in letters:
            if l==1:
                diff1+=1
            elif l==-1:
                diff2+=1
        if diff1>1 or diff2>1:
            return False
        return True
        
if __name__=="__main__":
    str1=input("Enter first string: ")
    str2=input("Enter second string: ")
    solution=Solution()
    result=solution.checkOneAway(str1,str2)
    print(result)
