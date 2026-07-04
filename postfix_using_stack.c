#include<stdio.>
#include<ctype.h>
int main(){
    int exp[100];
    int stack[100];
    int top=-1;
    int i,a,b,result;
    printf("enter the number:\n");
    scanf("%s", &exp[100]);
    for(i=0;exp[i]!="\0";i++){
        if(isdigit(exp[i])){
            stack[++top]=exp[i]-'0'
        }
        else if(exp[i]=='+'||exp[i]=='-'||exp[i]=='*'||exp[i]=="/"){
            if(top<0){
                printf("Invalid expression\n");
            }
            a=stack[top--];
            b=stack[top--];
            switch(exp[i]){
                case '+':
                    result=a+b;
                    break;
                case '-':
                    result=a-b;
                    break;
                case '*':
                    result=a*b;
                    break;
                case '/':
                    if(b==0){
                        printf("Error:Division by zero");
                        return 0;
                    }
                    result=a/b;
                    break;
                default:
                    printf("Invalid choice\n");
            }
            stack[++top]=result;
        }
        else{
            printf("Invalid expression\n");
            return 0;
        }
    }
    if(top!=0){
        printf("Invalid Expression\n");
    }
    else{
        printf("Result=%d",stack[top]);
    }
    return 0;
}