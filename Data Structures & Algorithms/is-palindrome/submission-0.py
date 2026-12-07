class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        new_str = ""

        for c in s:
            if c.isalnum():
                new_str += c.lower()

        l, r = 0, len(new_str)-1
        size = len(new_str) // 2

        for i in range(size):
            if(new_str[l] == new_str[r]):
                l += 1
                r -= 1
                continue
            else:
                return False

        return True
