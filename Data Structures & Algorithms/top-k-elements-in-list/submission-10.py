class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dictionary = {}
        returnList = []

        for num in nums:

            if num not in dictionary:
                dictionary[num] = 1
            elif num in dictionary:
                dictionary[num] += 1


        numbers = sorted(dictionary, key=lambda x: dictionary[x],reverse=True)

    

        
        return numbers[:k]