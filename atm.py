from datetime import datetime
pin = 1234
balance = 10000
transactions=[]
while True:
    print("Welcome to BOB ATM")
    print("Please insert ATM card")
    inserted = int(input("1 - Yes, 0 - No: "))

    if inserted == 1:
        user_pin = int(input("Enter PIN: "))
        if user_pin == pin:
            
            print("\nAvailable languages:")
            print("1. English")
            print("2. Kannada")
            print("3. Hindi")
            language = int(input("Select any one language: "))
            
            print("\nMenu:")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Balance")
            print("4. PIN change")
            
            option = int(input("Select any one option: "))
            
            if option == 1:  
                amount = int(input("Feed the cash: "))
                if amount % 100 == 0:
                    print("Cash has been accepted.")
                    balance += amount
                    transactions.append((-amount))
                    print("Updated Balance:", balance)
                else:
                    print("Invalid cash. Please feed only multiples of 100.")
            
            elif option == 2:  
                amount = int(input("Enter amount to withdraw: "))
                if amount % 100 != 0:
                    print("Enter amount in multiples of 100.")
                elif balance >= amount:
                    print("Take the cash.")
                    balance -= amount
                    print("Updated Balance:", balance)
                else:
                    print("Insufficient balance.")
            elif option == 3:
                datetime = datetime.now()  # Get current date and time
                date = datetime.strftime("%d/%m/%Y")   
                time = datetime.strftime("%H:%M:%S")   
                print(f'''
                      Date:{date}       Time:{time}
                      Balance:{balance}
                      transactions
                      ''')
                for transaction in transactions:
                    print(transaction)
                    print("Balance:",balance)
        
            elif option == 4:  
                new_pin = int(input("Enter new PIN: "))
                confirm_pin = int(input("Confirm new PIN: "))
                if new_pin == confirm_pin:
                    pin = new_pin
                    print("PIN successfully changed.")
                else:
                    print("PIN mismatch. Try again.")
            
            else:
                print("Invalid option. Try again")
        else:
            print("Incorrect PIN.")
    else:
        print("Card not inserted.")
