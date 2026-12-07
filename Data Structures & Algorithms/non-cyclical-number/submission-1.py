class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while True:
            digit = str(n)
            currentSum = 0
            for c in digit:
                currentDigit = int(c)
                currentSum += currentDigit * currentDigit

            if currentSum == 1:
                return True
            elif currentSum in seen:
                return False
            else:
                seen.add(currentSum)
                n = currentSum
                
