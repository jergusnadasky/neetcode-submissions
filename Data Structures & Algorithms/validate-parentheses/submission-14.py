class Solution:
    def isValid(self, s: str) -> bool:

        dictionary = {
            "}":"{",
            ")":"(",
            "]":"[",
        }

        print(s)
        stack = []


        for c in s:
            print(c)

            if c in "[{(":
                stack.append(c)


            elif c in dictionary:
                
                if len(stack) == 0:
                    return False
                if stack.pop() != dictionary[c]:
                    return False
        
        return len(stack) == 0