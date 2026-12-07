class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        returnList = []

        for i, num in enumerate(nums):
            diff = target - num

            if diff in seen:
                returnList.append(seen[diff])
                returnList.append(i)
                return returnList
            
            seen[num] = i
