#Expense Tracker
# Built by Robert Becerra
#A command line app to log and track personal expenses

expenses = []

def add_expense():
	name = input("What did you sepnd money on? ")
	amount = input("How much did it cost? ")
	try:	# try to convert the input into a float
		amount = float(amount)
	except ValueError:	 # except ValueError if it fails because the value is wrong, like if they put in a word instead of a number, then it will print the message and return to the start menu
		print("\nInvalid amount, please enter a number!\n")
		return	# returns to start menu
	expenses.append({"name": name, "amount": amount}) # adds to the expense list, with the name and amount as a dictionary, so we can pull from it later when we want to view expenses or calculate total
	print("\nExpense added!\n") # \n to break line before and after the message, so it looks nicer when printed

def view_expenses():
	if len(expenses) == 0:
		print("No expenses yet!")
	else:
		for expense in expenses:
			print(expense["name"], "-", "$" + str(expense["amount"])) # pulls from float and turns it into a string to print with the $ sign

def total_expenses():
	total = 0
	for expense in expenses:
		total = total + expense["amount"]
	print("Total spent: $" + str(total))

def main():
	while True:
		print("\n1. Add Expense") # \1 I dont like the program starting at the very top 
		print("2. View Expenses")
		print("3. View total")
		print("4. Quit")
		choice = input("Choose an option: ")

		if choice == "1":
			add_expense()
		elif choice == "2":
			view_expenses()
		elif choice == "3":
			total_expenses()
		elif choice == "4":
			break
		
main()
