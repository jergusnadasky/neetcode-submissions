import math

class Solution:
    def reverseBits(self, n: int) -> int:
        total = 0
        num = str(format(n, 'b').zfill(32))
        print((num))

        
        for i in range(31,-1,-1):
            if num[i] == ("1"):
                total += math.pow(2, i)

        return int(total)
        

        