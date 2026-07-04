#include<stdio.h>
#include<stdlib.h>

struct node{
    int data;
    struct node *next;
};
struct node *top=NULL;
void push(){
    struct node *newnode;
    int x;
    newnode = (struct node*)malloc(sizeof(struct node));
    printf("Enter a number");
    scanf("%d",&x);
    newnode->data=x;
    newnode->next=top;
    top=newnode;
    printf("element inserted");
}
void pop(){
    struct node *temp;
    temp=top;
    if(temp==NULL){
        printf("Stack Underflow\n");
    }
    else{
        printf("Deleted element %d", top->data);
        top=top->next;
        free(temp);
    }
}
void display(){
    struct node *temp;
    if (temp == NULL){
        printf("Stack id Empty\n");
    }
    while(temp!=NULL){
        temp=top;
        printf("%d", temp->data);
        temp=temp->next;
    }
}
void peek(){
    if(top==NULL){
        printf("Stack is empty\n");
    }
    else{
        printf("Top element is %d", top->data);
        top=top->next;
    }
}
int main(){
    int choice, x;
    
        printf("1. Push");
        printf("2. Peek");
        printf("3. Display");
        printf("4. Peek");
        printf("Enter your choice");
        scanf("%d",&choice);
        switch(choice){
            case 1:
                printf("Enter element to push");
                scanf("%d",&x);
                push();
                break;
            case 2:
                pop();
                break;
            case 3:
                display();
                break;
            case 4:
                peek();
                break;
            default:
                printf("Invalid input\n");
        }
    
    return 0;
}