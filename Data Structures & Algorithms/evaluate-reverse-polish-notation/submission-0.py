class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ("+", "-", "*", "/")
        stack = []

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                b = stack.pop()          
                a = stack.pop()          
                if token == "+":
                    res = a + b
                elif token == "-":
                    res = a - b
                elif token == "*":
                    res = a * b
                elif token == "/":
                    res = int(a / b)

                stack.append(res)

        return stack.pop()