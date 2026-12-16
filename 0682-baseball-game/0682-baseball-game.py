class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        for i in operations:
            if i == "C":
                if stack: stack.pop()
            elif i == "D":
                if stack: stack.append( stack[-1]*2)
            elif i == "+":
                stack.append(stack[-1]+stack[-2])
            else: stack.append(int(i))
        return sum(stack)
        