# #ATM MACHINE
# '''
# ATM WITHDRAWL OPTIONS U NEED TO CODE
# '''
# pavani_SBI_AC_details = {"Name":"Pavani",
#                          "ATM PIN":"1984",
#                          "Balance":9000}
# print("WELCOME TO SBI ATM")
# print("Please enter your card ")
# user_pin = input("Please enter your 4 digit pin:")
# if len(user_pin) == 4:
#     if user_pin in indu_union_ac_details["ATM PIN"]:
#         Choice_ = int(input("\n1.Withdraw \n2.Deposite: "))
#         if Choice_ == 1:
#             Withdraw_M = int(input("Enter amout  you want to withdraw: "))

#             if Withdraw_M <= indu_union_ac_details['Balance'] and Withdraw_M:
#                 indu_union_ac_details['Balance'] -= Withdraw_M:
#                 print("Please wait unlike money process")
#             else:
#                 print("Insuffient funds or change is not getable")
#         elif choice==2:
#             Deposit = int(input("Enter amount you wanna deposit: "))
#             if Deposit >=1000 and Deposit %100 == 0:
#                pavani_SBI_AC_details['Balance'] += Deposit
#                print("Your money deposited into your acc")
#                print(pavani_SBI_AC_details['Balance'])
#            else :
#                print("Please deposit amount greater than 1000 and no chnage.")
            
#         else:
#      else:
#          print("Please enter correct pin")
# else:
#     print("Please enter only 4 digit pin")

class ATM:
    def __init__(self, pin, balance):
        self.pin = pin
        self.balance = balance
        self.history = []

    def check_pin(self):
        attempts = 3

        while attempts > 0:
            try:
                entered_pin = int(input("Enter ATM PIN: "))
            except:
                print("Invalid input! PIN must be numeric.")
                continue

            if entered_pin == self.pin:
                print("PIN Verified Successfully")
                self.menu()
                return
            else:
                attempts -= 1
                print("Wrong PIN")

                if attempts > 0:
                    print("Attempts left:", attempts)

        print("ATM Blocked! 3 wrong attempts.")

    def menu(self):
        while True:
            print("\n----- ATM MENU -----")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transaction History")
            print("5. Exit")

            try:
                choice = int(input("Enter your choice: "))
            except:
                print("Invalid choice input")
                continue

            if choice == 1:
                print("Balance:", self.balance)

            elif choice == 2:
                amount = float(input("Enter deposit amount: "))

                if amount <= 0:
                    print("Invalid amount")
                else:
                    self.balance += amount
                    self.history.append(f"+ ₹{amount} Deposited")
                    print("Deposited Successfully")

            elif choice == 3:
                amount = float(input("Enter withdraw amount: "))

                if amount <= 0:
                    print("Invalid amount")

                elif amount <= self.balance:
                    self.balance -= amount
                    self.history.append(f"- ₹{amount} Withdrawn")
                    print("Withdrawal Successful")

                else:
                    print("Insufficient Balance")

            elif choice == 4:
                print("\n--- History ---")
                if not self.history:
                    print("No transactions yet")
                else:
                    for h in self.history:
                        print(h)

            elif choice == 5:
                print("Thank you!")
                break

            else:
                print("Invalid choice")


balance = 12000 #int(input("Enter balance: "))
atm = ATM(2705, balance)
atm.check_pin()

