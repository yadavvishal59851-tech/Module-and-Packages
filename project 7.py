import time
import math
import uuid
import random
from datetime import datetime

print("\n Welcome to Multi-utility Toolkirt")

def datetime_menu():
    while True :
        print('\nDatetime and Time Operation')
        print("1.Display current date and time")
        print("2.Calculate difference between two dates/times")
        print("3.Format date into custom format")
        print("4.stopwatch")
        print("5.Countdown Timer")
        print("6.Back to Main Menu")
    
        sub_choice = int(input("Enter your choice "))
        if sub_choice == 1:
            current_time = datetime.now()
            print(current_time)
        elif sub_choice == 2:
            dt1 = input("Enter first date:(YYYY-MM-DD)")            
            dt2 = input("Enter second date:(YYYY-MM-DD)")
            
            t1 = datetime.strptime(dt1,"%Y-%m-%d")
            t2 = datetime.strptime(dt2,"%Y-%m-%d")
            diff = abs(t2-t1)
            print("difference:",diff.days,"days")
        elif sub_choice == 3:
            date = input("Enter your customize date(%d-%m-%Y)")
            formatted_date = datetime.now().strftime(date)
            print("formated_date: ",formatted_date)
        elif sub_choice == 4:
            input("press Enter to start the stopwatch: ")
            start = time.time()
            input("press Enter to stop the stopwatch: ")
            stop = time.time()
            elapsed_time = stop - start
            print(elapsed_time,"seconds")
        
        elif sub_choice == 5:
            second = int(input("Enter the countdown time: "))
            while second > 0:
                print("\n Time left",second)
                time.sleep(1)
                second -= 1
                if second == 0:
                    print("times up")
        elif sub_choice ==6:
             print("back to the menu")
             break
            

def math_menu():
    while True:
        print("\n Mathmatical Operations")
        print("1.Calculate factorial")
        print("2.Solve Compound Interest")
        print("3.Trigonometric Calculations")
        print("4.Area of Geometrical Shapes")
        print("5.Back to Main Menu ")
        sub_choice = int(input("Enter your choice: "))
        
        if sub_choice == 1: 
           n = int(input("Enter a number: "))
           print(math.factorial(n))
        elif sub_choice == 2:
            P = float(input("Enter the Principal amount: "))
            R = float(input("Enter the rate of interest: "))
            T = float(input("Enter time(in years): "))
            A = P * (1+R/100)**T 
            CI = A - P
            print(CI)
        elif sub_choice == 3:
            angle = int(input("Enter the angle : "))
            sin_value = math.sin(math.radians(angle))
            cos_value = math.cos(math.radians(angle))
            tan_value = math.tan(math.radians(angle))
            
            
            print("sin",angle,'=',sin_value)
            print("cos",angle,'=',cos_value)
            print("tan",angle,'=',tan_value)
        
        
        elif sub_choice == 4:
            print("\n Area of geometrical shapes")
            print("1.area of circle") 
            print("2.area of square") 
            print("3.area of triangle") 
            print("4.area of rectangle")
            area_choice = int(input("select the option to find area: "))
            if area_choice == 1:
                r = int(input("Enter the value of radius(cm): "))
                circle = math.pi*r*r
                print(circle)
            elif area_choice == 2:
                side = int(input("Enter the value of side in (cm): "))
                square = math.pow(side,2)
                print(square)
            elif area_choice == 3:
                b = float(input("Enter the breadth of triangle: "))
                h = float(input("Enter the height  of triangle: "))

                triangle = 1/2*(b*h)
                print(triangle)
            elif area_choice == 4:
                l = float(input("Enter the lenght of rectangle: "))
                b = float(input("Enter the breadth of rectangle: "))

                rectangle = l * b
                print(rectangle)
            elif area_choice == 5:
                print("Back to menu")
        break
    
def random_menu():
    while True:
        print("\n Random Data Generation ")
        print("1.Generate random number")
        print("2.Generate random list")
        print("3.Create Random password")
        print("4.Generate Random OTP")
        print("5.Back to Main Menu")
        sub_choice = int(input("Enter the choice : "))
        if sub_choice == 1:
            num = random.randint(1,10)
            print(num)
        elif sub_choice == 2:
            num = random.sample(range(1,10),5)
            print(num)
        elif sub_choice == 3:
            LOP = int(input("Enter the length of password: "))
            char ="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890@#$%"
            password = ''.join(random.choice(char)for i in range(LOP))
            print(password)
        elif sub_choice == 4:
            OTP = random.randint(1000,9999)
            print(OTP)
        elif sub_choice == 5:
            print("back to menu")
            break
    
def file_menu():
    while True:
        print("\nFile Operation")
        print("1.Create a new file")
        print("2.write to a file")
        print("3.Read from a file")
        print("4.Append to a file")
        print("5.Back to menu")

        sub_choice = int(input("Enter your choice: "))
        if sub_choice == 1:
            file_name = input("Enter file Name: ")
            open(file_name,"w").close
            print("File Created Succesfully")
        elif sub_choice == 2:
            file_name = input("Enter File Name: ")
            data = input("Enter Data: ")
            with open (file_name,"w") as f:
                f.write(data)
                print("Data Written Successfully")
        elif sub_choice == 3:
            file_name = input("Enter File Name: ")
            with open(file_name,"r") as f:
                print(f.read())
        elif sub_choice == 4:
            file_name = input("Enter File Name: ")
            data = input("Enter Data To Append: ")
            with open(file_name,"a")as f:
                f.write("\n" + data)
                print("data added successfully")
        elif sub_choice == 5:
            print("Back to the menu")
            break
def Main_menu():
   while True: 
     print("\n choose an option")
     print('1.Datetime and Timeoperation')
     print("2.Mathematical Operation")
     print("3.Random Data Generation")
     print("4.Generate unique identifiers(uuid)")
     print("5.File operation(Custom module)")
     print("6.Explore Module attribute(dir())")
     print("7.Exit")
     choice = int(input("Enter your choice: "))
     if choice == 1:
        datetime_menu()
     elif choice == 2:
        math_menu()
     elif choice == 3:
        random_menu()
     elif choice == 4:
        print("Generated Uuid:",uuid.uuid4)
     elif choice == 5:
         file_menu()
     elif choice == 6:
        module_name = input("Enter the Module Name: ")
        print(dir(__import__(module_name)))

     elif choice == 7:
        print("Exit")
        break
     else:
         print("Invalid Choice! Try Again")
         
if __name__ == "__main__":
   Main_menu()

            



