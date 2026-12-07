class Solution:
    def isPalindrome(self, s: str) -> bool:
        newString = ""

        for c in s:
            if c.isalnum():
                newString += c.lower()

        l,r = 0, len(newString)-1
        size = len(newString) // 2

        for i in range(size):
            if(newString[l] == newString[r]):
                l += 1
                r -= 1
                continue
            else:
                return False
        return True