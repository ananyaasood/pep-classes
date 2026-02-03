file_name="ATM_data.txt"
#balance is a global variable that stores money
balance=1000
#pin is a global variable that stores ATM pin
pin="1234"

#LOAD DATA
def load_data():
    global balance,pin
    try:
        #open a file in read mode
        file=open(file_name,"r")
        #read all lines from the file into a list
        lines=file.readlines()
        #close the file after reading
        file.close()
        #first line contains pin, strip removes \n
        pin=lines[0].strip()
        #second line contains balance
        balance=int(lines[1].strip())

    except:
        #if file does not exist or error occurs
        #pass means 'Do Nothing'
        #program will use default balance and pin
        pass

#CHECCK BALANCE
def check_balance():
    print("Your balance is: ",balance)
    
#SAVE DATA
def save_data():
    #opening file in write mode
    file=open(file_name,"w")
    #write a pin into a file and go to next line
    file.write(pin+"\n")
    #write balance as string
    file.write(str (balance))
    #close the file
    file.close()

#DEPOSITE MONEY
def deposite_money():
    #global allows changing orignal balance
    global balance
    try:
        amount=int(input("Enter amount to deposite: "))
        balance=balance+amount
        #save updated balance to the file
        save_data()
        print("Money deposited Successfully")
    except:
        print("Please Enter numbers only")

#WITHDRAW MONEY
def withdraw_money():
    global balance
    try:
        amount=int(input("Enter amount to withdraw: "))
        if (amount>balance):
                   print("Insufficient balance")
        else:
            balance=balance-amount
            save_data()
            print("Please collect your cash")
    except:
            print("Please enter number only")

#CHANGE PIN
def change_pin():
    global pin
    #ask user for old pin
    old_pin = input("Enter the old pin:")
    #check if old pin matches
    if old_pin == pin:
        #ask for new pin
        new_pin=input("Enter New pin: ")
        pin=new_pin
        save_data()
        print("PIN Changed Successfully")
    else:
        print("Incorrect PIN")

#MAIN PROGRAM
def main():
    #load data when program starts
    load_data()
    #ask user to enter a pin
    user_pin=input("Enter the pin: ")
    #if pin is wrong stop the program'
    if user_pin!=pin:
        print("Incorrect PIN")
        return
    while True:
        print("\n------------------ATM MENU------------------------")
        print("1. Check balance")
        print("2. Deposite Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Exit")
        choice=input("Enter Your Choice: ")
        if choice=="1":
            check_balance()
        elif choice=="2":
            deposite_money()
        elif choice=="3":
            withdraw_money()
        elif choice=="4":
            change_pin()
        elif choice=="5":
            print("Thankyou for using ATM")
            break

main()








    
