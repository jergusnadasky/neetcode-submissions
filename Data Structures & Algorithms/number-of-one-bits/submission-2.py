class Solution:
    def hammingWeight(self, n: int) -> int:
        num = str(format(n,'b'))
        total = 0
        print(num)
        for c in num:
            if c == "1":
                total += 1
        
        return total