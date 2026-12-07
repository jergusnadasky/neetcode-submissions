class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        n = len(nums)
        data = set(nums)

        for i in range(n+1):
            if i not in data:
                return int(i)

        return 0