    # Import required modules
    # Import module syntax: import module_name

    # import module
import addition

    # importing function from module:
    #syntax: from module_name import func_name
from subraction import sub
import multiplication
from division import div

    #main block 
if __name__ == "__main__":
        # main code
    print("welcome to small calculator")
    while True:
        print("Select Operation: \n 1.Addition \n 2.Multiplication \n 3.Subraction \n 4.Division \n 5.Exit")
        choice = int(input("Enter your operation:"))
        if choice == 1:
            x,y = map(int,input("enter two numbers seperately").split())
            res = addition.add(a=x, b=y)
            print(res) 
        elif choice == 2:
            x,y = map(int,input("enter two numbers seperately").split())
            res = multiplication.mul(a=x, b=y)
            print(res) 
        elif choice == 3:
            x,y = map(int,input("enter two numbers seperately").split())
            res = sub(a=x, b=y)
            print(res) 
        elif choice == 4:
            x,y = map(int,input("enter two numbers seperately").split())
            res = div(a=x, b=y)
            print(res)
        elif choice == 5:
            print("Bye bro")
            break 
        else:
            print("invalid choice") 