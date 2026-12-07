class Solution:
    def isValid(self, s: str) -> bool:

        dictionary = {
            "}":"{",
            ")":"(",
            "]":"[",
        }
        stack = []


        for c in s:

            if c in "[{(":
                stack.append(c)


            elif c in dictionary:
                
                if len(stack) == 0:
                    return False
                if stack.pop() != dictionary[c]:
                    return False
        
        return len(stack) == 0