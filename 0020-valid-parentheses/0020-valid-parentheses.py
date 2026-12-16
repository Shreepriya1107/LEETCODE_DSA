class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        ''' for ch in s:
            if ch in"({[" :
                stack.append(ch)
            else:
                if not stack:
                    return False
                top = stack.pop()
                if (ch == ")" and top!= "(") or (ch == "}" and top!= "{") or (ch == "]" and top!= "["):
                    return False
        return len(stack) == 0'''

        for i in s:
            if i == "(":
                stack.append(")")
            elif i == "[":
                stack.append("]")
            elif i == "{":
                stack.append("}")
            elif len(stack)==0 or i!=stack.pop():
                return False
        return len(stack)==0 
