history_file="calculator_history.txt"

def show_history():
    file=open(history_file,"r")
    content=file.readlines()
    if len(content)==0:
        print("No history found")
    else:
        for line in content:
            print(line.strip())
    file.close()

def clear_history():
    file=open(history_file,"w")
    file.close()
    print("History cleared")

def save_to_history(equation,result):
    file=open(history_file,"a")
    file.write(equation + '=' + str(result) +"\n")
    file.close()
    
def calculate(user_input):
    parts=user_input.split()
    if len(parts)!=3:
        print("Invalid input")
    
    num1=float(parts[0])
    op=parts[1]
    num2=float(parts[2])

    if op=="+":
        result=num1+num2
    elif op=="-":
        result=num1-num2
    elif op=="*":
        result=num1*num2
    elif op=='/':
        if num2==0:
            print("ZeroDivisionError")
            return
        result=num1/num2
    else:
        print("Invalid input. Use only +,-,*,/")
        return
    
    if int(result)==result:
        result=int(result)
    
    print("Result:",result)
    save_to_history(user_input,result)

def main():
    print("--- SIMPLE CALCULATOR (type history,clear or exit)")
    while True:
        user_input=input("Enter calculation (+,-,*,/) or command (history,clear and exit )")
        if user_input=='exit':
            print("Goodbye")
            break
        elif user_input=='history':
            show_history()
        elif user_input=='clear':
            clear_history()
        else:
            calculate(user_input)
        
main()
#give the spaces between the operators and operands when you give the input