class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        heap = []

        for i in range(len(stones)):
            heapq.heappush(heap,-1 * stones[i])

        while len(heap) > 1:

            

            
            stone1 = -1*heapq.heappop(heap)
            stone2 = -1*heapq.heappop(heap)

            if stone1 == stone2:
                continue
            elif stone1 > stone2:
                heapq.heappush(heap,-1 * (stone1-stone2))
                continue
            elif stone1 < stone2:
                heapq.heappush(heap,-1 * (stone2 - stone1))
                continue

        if len(heap) == 0:
                return 0
            
        return -1*heapq.heappop(heap)
        