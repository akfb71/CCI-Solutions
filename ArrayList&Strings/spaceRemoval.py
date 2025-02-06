#replace all spaces in the given string with %20 (URLify)
#Assumption: Enough space at the end of the given string to add more characters, remove leading and trailing spaces
#Complexity:O(N)
class Solution:
    def URLify(self, str):
        str=(str.strip()).replace(" ",'%20')
        return str
    
if __name__=='__main__':
    str=input("Enter the string: ")
    solution=Solution()
    result=solution.URLify(str)
    print(result)
