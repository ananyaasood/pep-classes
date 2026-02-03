#EXPENSE TRACKER
file_name="expense_track.txt"
expenses=[]

#load all the expenses
def load_expenses():
    global expenses
    try:
        file=open(file_name,"r")
        lines=file.readlines()
        file.close()
    for line in lines:
        line=line.strip()
        amount,category,note=line.split(",")
        expense = {"amount":int(amount),"category":category,"note":note}
        expense.append=expense
    except:
        pass

#save expenses
def save_expenses():
    file=open(file_name,"w")
    file.write(str(expenses))
    file.close()

#add expense
def add_expense():
    global total_expense
    try:
        expense=int(input("Enter your expense: "))
        save_expenses()
        print("Expense added successfully")
    except:
        print("Please Enter numbers only")

#view expenses
def view_expense():
    print("Your Expense is: ",expense)

#total expense
def total_expense():
    
    
