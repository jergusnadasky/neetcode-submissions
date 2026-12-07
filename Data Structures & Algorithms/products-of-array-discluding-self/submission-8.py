class Solution:

    
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        product = 1
        zero_count = 0
        returnList = []

        for num in nums:
            if num != 0:
                product *= num
            if num == 0:
                zero_count += 1
                

        for num in nums:


            if zero_count >= 2:
                returnList.append(0)
                continue

            if zero_count == 1:
                if num == 0:
                    returnList.append(product)
                if num != 0:
                    returnList.append(0)

            if zero_count == 0:
                returnList.append(product//num)

        return returnList