class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        greatestArea = 0

        l , r = 0 , len(heights) - 1

        for _ in heights:
            height = min(heights[r], heights[l])
            width = r - l
            greatestArea = max(greatestArea, height * width)

            if(heights[l] < heights[r]):
                l += 1
                
            elif heights [l] >= heights[r]:
                r -= 1

            #elif heights [l] == heights[r]:
                
        return greatestArea