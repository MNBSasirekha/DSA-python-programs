pairs={ '(':')' , '{':'}' , '[':']' }
stack=[]
count=0
s = "()[]{}"
for ch in s:
    if ch in pairs:
        stack.append(ch)
        print(stack)
    else:
        if not stack:
           print(False)
        top=stack.pop()
        print(stack)
        print()
        if pairs[top]!=ch:
            print(False)

print(len(stack)==0)
        
