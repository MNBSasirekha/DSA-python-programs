#include<stdio.h>
#include<stdlib.h>
struct node{
    int data;
    struct node *naxt;
};
struct node *front=NULL;
struct node *rear =NULL;
void enqueue(int value){
    struct node *newnode;
    newnode=(struct node*)malloc(sizeof(struct node));
    newnode->data=value;
    newnode->next=NULL;
    if(front==NULL){
        front=rear=newnode;
    }
    else{
        rear->next=newnode;
        rear=newnode;
    }
    printf("Inserted element %d\n", value);
}
void dequeue(){
    struct node *temp;
    if(front==NULL){
        printf("Queue Underflow\n");
    }
    else{
        temp=front
        printf("Deleted element is %d", front->data);
        front=front->next;
        free(temp);
        if(front==NULL){
            rear=NULL;
        }
    }
}
void display(){
    struct node *temp;
    temp=front;
    if(front==NULL){
        printf("Queue is empty\n");
    }
    while(temp!=NULL){
        printf("%d", temp->data);
        temp=temp->next;
    }
}
int main(){
     int choice, value;
    while(1){
        printf("1. Enqueue");
        printf("2. Dequeue");
        printf("3. Display");
        printf("4. Exit");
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
            case 4:
                return 0;
            default:
                printf("Invalid input\n");
        }
    }
    return 0;
}