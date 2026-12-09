class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []
        for token in tokens:
            if token not in "+-*/":
                s.append(token)
            else:
                b = int(s.pop())
                a = int(s.pop())
                if token == "+":
                    s.append(a + b)
                if token == "-":
                    s.append(a - b)
                if token == "*":
                    s.append(a * b)
                if token == "/":
                    s.append(a / b)
        return int(s[-1])
        