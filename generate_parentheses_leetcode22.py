def parenthesis(n,index=0,total=0,result=None,brackets=None):
    if result is None:
        result=[]
    if brackets is None:
        brackets=[""]*(n*2)
    if index>=len(brackets):
        if total==0:
            result.append("".join(brackets))
        return
    if total<n:
        brackets[index]="("
        parenthesis(n,index+1,total+1,result,brackets)
    if total>0:
        brackets[index]=")"
        parenthesis(n,index+1,total-1,result,brackets)
    return result

print(parenthesis(3))