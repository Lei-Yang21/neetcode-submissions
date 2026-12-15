class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        parenthesis = {"{":"}", "[":"]","(":")"}
        for c in s:
            if c in parenthesis.keys():
                stack.append(c)
            else:
                if len(stack) == 0:
                    return False
                current = stack.pop()
                if parenthesis[current]!=c:
                    return False
        return len(stack) == 0

    

            
    








        