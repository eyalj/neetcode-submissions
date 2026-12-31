from collections import deque

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if t not in "*+-/":
                stack.append(t)
                continue
            b = int(stack.pop())
            a = int(stack.pop())
            if t == "+":
                stack.append(a + b)
            elif t == "-":
                stack.append(a - b)
            elif t == "*":
                stack.append(a * b)
            else:
                stack.append(a / b)
        return int(stack.pop())