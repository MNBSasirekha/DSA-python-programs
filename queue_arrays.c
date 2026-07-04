#include<stdio.h>
#define MAX 5
int queue[MAX];
int front=-1,rear=-1;

void enqueue(int value){
    if(rear==MAX-1){
        printf("Stack Overflow");
    }
    else{
        if(front==-1){
            front = 0;
        }
        rear++;
        queue[rear]=value;
        printf("Inserted %d", value);
    }
}
void dequeue(){
    if(front == -1 || front>rear){
        printf("Queue is empty\n");
    }
    else{
        printf("%d element is deleted", queue[front]);
        front++;
    }
}
void display(){
    if(front==-1 || front>rear){
        printf("Queue is empty\n");
    }
    else{
        printf("Queue Elements:");
        for(int i=front;i<=rear;i++){
            printf("%d",queue[i]);
        }
    }
    printf("\n")
}
int main(){
    int choice, value;
    while(1){
        printf("1. Enqueue");
        printf("2. Dequeue");
        printf("3. Display");
        printf("Enter your choice");
        scanf("%d",&choice);
        switch(choice){
            case 1:
                printf("Enter element to push");
                scanf("%d",&value);
                enqueue(value);
                break;
            case 2:
                dequeue();
                break;
            case 3:
                display();
                break;
            default:
                printf("Invalid input\n");
        }
    }
    return 0;
}