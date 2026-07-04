class Solution:
    def PostfixtoPrefix(self,s):
        stack=[]
        
        for char in s[::-1]:
            if char.isalnum():
                stack.append(char)
            else:
                operand1=stack.pop()
                operand2=stack.pop()
                new_expr=f"({operand1}{operand2}{char})"
                stack.append(new_expr)

            return stack[-1]