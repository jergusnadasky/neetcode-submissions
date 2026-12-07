class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        digit = ""

        for i in range(len(digits)):
            digit += str(digits[i])

        digit = int(digit)

        digit += 1

        digit = str(digit)

        returnList = []
        
        print(digit)
        print(type(digit))

        for i in range(len(digit)):
            returnList.append(int(digit[i]))

        return returnList