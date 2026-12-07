class Solution:
    def countBits(self, n: int) -> List[int]:

        ans = [0]

        for i in range(1,n+1):
            binary = format(i,'b')
            ans.append(binary.count('1'))
        
        return ans