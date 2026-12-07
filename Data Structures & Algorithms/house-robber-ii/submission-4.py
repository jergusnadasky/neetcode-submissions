class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]

            
        robFirst = []

        skipFirst = []

        #init robFirst
        robFirst.append(nums[0])
        robFirst.append(max(nums[0],nums[1]))

        for i in range(2,len(nums)-1):
            robFirst.append(max(robFirst[i-2] + nums[i], robFirst[i-1]))


        #init skipFirst
        skipFirst.append(0)
        skipFirst.append(max(0,nums[1]))

        for i in range(2,len(nums)):
            skipFirst.append(max(skipFirst[i-2] + nums[i], skipFirst[i-1]))

        return max(robFirst[-1], skipFirst[-1])