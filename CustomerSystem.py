# Throughout this project, the use of data structures are not permitted 
# Minimal built in functions are to be used and the majority of functions must be
# created yourself
# More packages may be imported in the space below if approved by your instructor

import os
print(os.getcwd())

def printMenu():
    print('''
          Customer and Sales System\n
          1. Enter Customer Information\n
          2. Generate Customer data file\n
          3. Report on total Sales (Not done in this part)\n
          4. Check for fraud in sales data (Not done in this part)\n
          9. Quit\n
          Enter menu option (1-9)
          ''')

'''
     Here the user will input their information.
     The information they input will be stored in the CustomerData file
     It will open and append the information into the file.
     The information will be written, stored and closed
     Until they wish to generate the information to see.
'''
def enterCustomerInfo():
    folder = os.getcwd()
    file_name = folder + "\\CustomerSystem\\"+"CustomerData.txt"
    customer_files = open("CustomerData.txt","a")
    a= input
    b = input
    first_name = str(input("First Name: "))
    last_name = str(input("Last Name: "))
    city = str(input("City: "))
    postal_code = input( "Postal Code: ")
    validatePostalCode(postal_code)
    credit_card_num = input("CreditCard Number: ")
    validateCreditCard(credit_card_num)

    customer_files.writelines(first_name)
    customer_files.writelines(" | ")
    customer_files.writelines(last_name)
    customer_files.writelines(" | ")
    customer_files.writelines(city)
    customer_files.writelines(" | ")
    customer_files.writelines(postal_code)
    customer_files.writelines(" | ")
    customer_files.writelines(credit_card_num)
    customer_files.writelines(" \n")
    customer_files.close()

    
'''
    This function is to be edited to achieve the task.
    It is your decision to make this function a procedural or functional type
    You may place as many or as few parameters as needed
    This function may also be broken down further depending on your algorithm/approach
'''
def validatePostalCode(postal_code):
    file = open("postal_codes.csv","r")
    postal_code = postal_code.upper()
    postal_code = postal_code[:3]
    print(postal_code)
    print(file.read())
    if postal_code.find(postal_code) in file: #this part error, fix
        print("yay")
        return(postal_code)
    else:
        print("error, try again")
        enterCustomerInfo()

    #file = open("postal_codes.csv","r")
   # print(file.read())
    file.close()
    #if postal_code not in postal._codes.csv
    

'''
    This function is to be edited to achieve the task.
    It is your decision to make this function a procedural or functional type
    You may place as many or as few parameters as needed
    This function may also be broken down further depending on your algorithm/approach
'''
def validateCreditCard(credit_card_num):
    credit_card_num = [int(num) for num in credit_card_num] #change this
    print(credit_card_num)
    #try and except  can be used here for int only inputs
    
    #use loop
    #num in place[odd]
    #= total = sum1
    #lost cause, dont know hhats going on, moov on
    pass    # Remove this pass statement and add your own code below


'''
    Here the inputs and data given from user will become shown and presented to user.
    It will simply open file, read, print then close.
'''
def generateCustomerDataFile():
    customer_files = open("CustomerData.txt","r")
    print(customer_files.read())
    customer_files.close()
    

####################################################################
#       ADDITIONAL METHODS MAY BE ADDED BELOW IF NECESSARY         #
####################################################################




####################################################################
#                            MAIN PROGRAM                          #
#           DO NOT EDIT ANY CODE EXCEPT WHERE INDICATED            #
####################################################################

# Do not edit any of these variables
userInput = ""
enterCustomerOption = "1"
generateCustomerOption = "2"
exitCondition = "9"

# More variables for the main may be declared in the space below
user_id = 0

while userInput != exitCondition:
    printMenu()                 # Printing out the main menu
    userInput = input();        # User selection from the menu

    if userInput == enterCustomerOption:
        # Only the line below may be editted based on the parameter list and how you design the method return
        # Any necessary variables may be added to this if section, but nowhere else in the code
        user_id = user_id +1                  
        print("\nYour user ID is: ",user_id)
        print()
        enterCustomerInfo()
        
        
    elif userInput == generateCustomerOption: 
        # Only the line below may be editted based on the parameter list and how you design the method return
        generateCustomerDataFile()

    else:
        print("Please type in a valid option (A number from 1-9)")

#Exits once the user types 
print("Program Terminated")

#[SIDE NOTE: sorry for late. struggles were made. feedback for proper code adjustment is Very much appreciated.] 
