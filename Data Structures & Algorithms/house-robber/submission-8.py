class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0],nums[1])
        
        prevPrev = nums[0]
        prev = max(nums[0],nums[1])

        for _ in range(2, len(nums)):
            curr = max(prevPrev + nums[_], prev)
            prevPrev = prev
            prev = max(prevPrev,curr)

        return curr