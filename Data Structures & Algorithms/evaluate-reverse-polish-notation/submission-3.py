class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        OPERATIONS = ["+", "*", "/", "-"]

        stack = []

        if len(tokens) == 1:
            return int(tokens[0])

        for i in range(len(tokens)):
            if tokens[i] not in OPERATIONS:
                stack.append(tokens[i])
                continue
            elif tokens[i] in OPERATIONS:
                second = int(stack.pop())
                first = int(stack.pop())

                operator = tokens[i]

                if operator == "*":
                    stack.append(first * second)
                if operator == "+":
                    stack.append(first + second)
                if operator == "-":
                    stack.append(first - second)
                if operator == "/":
                    stack.append(first / second)
                

        return int(stack.pop())    

