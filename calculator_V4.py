#=============== :: Functions :: ======================#
def add(x, y):
    return x + y
def sub(x, y):
    return x - y
def mult(x, y):
    return x * y
def div(x, y):
    if y==0:
        raise ZeroDivisionError ("\033[92mDivision dy ZERO ix not allawed\033[0m")
    return x / y
#=============== :: Author Information :: ======================#
def author_info():
    print ("\033[95m=\033[0m"*20,"\033[95mAuthor Information\033[0m","\033[95m=\033[0m"*20)
    print("\033[95mName\t \t:\033[0m", "\033[95mTechvalvi _Shailesh_Valvi\033[0m")
    print("\033[95mCoded In\t:\033[0m","\033[95mPython\033[0m")
    print("\033[95mProgram\t \t:\033[0m", "\033[95mMini Calculator V4\033[0m")
    print("\033[95mGitHub\t \t: https://github.com/TechValvi\033[0m")
    print("\033[95mVersion\t \t: 4.0 \033[0m")
#=============== :: Save History :: ======================#
def save_history(text): 
    with open("history.txt", "a") as file:
        file.write(text + "\n") 
#=============== :: View History :: ======================#
def view_history(): 
    with open("history.txt", "r") as file: 
        print("\033[92m\n========= History =========\033[0m") 
        print(file.read()) 
#=============== :: Dictionary For adding function stor:: ===================#
operations = { 
    "1": add, 
    "2": sub, 
    "3": mult, 
    "4": div, 
    } 
symbols = { 
    "1" : "+", 
    "2" : "-", 
    "3" : "*", 
    "4" : "/" 
    }
def draw_line():
    print ("*" *43)
def menu():
        author_info()
        draw_line()
        #=============== :: Menu :: ======================#
        print("1. For Addition") 
        print("2. For Subtraction") 
        print("3. For Multiplication") 
        print("4. For Division") 
        print("5. For View History") 
        print("0. For Exit")
#=============== :: Main loop :: ======================#
while True:
     draw_line()
     print("\n", "||","="*8,"Mini Calculator V4 ","="*8,"||","\n")
     draw_line()
     menu()
     draw_line()
     #=============== :: User Choice :: ================#
     uc = (input("\033[93mEnter Your choice:  \033[0m"))
     draw_line()
     #=============== :: View History and Program break :: ================#
     if uc == "0":
         draw_line()
         print ("\033[93m=\033[0m"*20,"\033[93m Thank You for Using Mini calculator V4\033[0m","\033[93m=\033[0m"*20)
         break
     elif uc == "5": 
        view_history() 
        draw_line()
     elif uc in operations:
        #=============== :: Number Input and Calculations :: ================#
        try:
            n1 = float(input("Enter First Number : ")) 
            n2 = float(input("Enter Second Number : "))
            result = operations[uc](n1,n2)
         
        except ValueError:
                            print("\033[92m Please Enter Numbers Only \033[0m")
                            continue
        except ZeroDivisionError as error:
                    print(error)
                    continue       
        else:
                 text = f"{n1} {symbols[uc]} {n2}={result}"
                 print(f"Answer = {result}")
                 save_history(text)
        
        finally:
            print("\033[92mCalculation Step Finished\033[0m")
     else:
         print("\033[92m***Please Enter a Valid Choice***\033[0m")