class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        returnList = []

        for num in nums:
            if num in seen:
                seen[num] +=1
            else:
                seen[num] = 1

        data = sorted(seen.items(), key=lambda x: x[1], reverse=True)
        
        for i in range(k):
            returnList.append(data[i][0])

        return returnList