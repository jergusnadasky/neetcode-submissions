class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_as_set = set(nums)
        longest = 0

        for num in nums:
            
            if num-1 in nums_as_set:
                continue

            if num - 1 not in nums_as_set:
                length = 0
                while( num + length) in nums_as_set:
                    length +=1
                longest = max(longest,length)

        return longest
            
       
            