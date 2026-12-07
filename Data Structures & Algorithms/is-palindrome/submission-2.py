class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        newString = ""

        for c in s:
            if c.isalnum():
                newString += c.lower()
        
        l,r = 0, len(newString)-1

        half = len(newString) // 2

        while l < r:
            print(newString[l],newString[r])
            if(newString[l] == newString[r]):
                l += 1
                r -= 1
            else:
                return False

        return True