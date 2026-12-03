class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {'(': ')', '[': ']', '{': '}'}
        for c in s:
            if c in d:
                stack.append(d[c])
            else:
                if stack==[] or c!=stack[-1]:
                    return False
                else:
                    stack.pop()                
        return stack==[]
