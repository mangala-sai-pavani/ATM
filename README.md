# 🏧 ATM Management System (Python OOP)

A simple **ATM Management System** built using **Python** and **Object-Oriented Programming (OOP)** concepts. This project simulates the basic functionalities of an ATM, including PIN authentication, balance inquiry, cash deposit, cash withdrawal, and transaction history.

---

## 📌 Features

- 🔐 Secure PIN verification (3 attempts)
- 💰 Check account balance
- ➕ Deposit money
- ➖ Withdraw money
- 📜 View transaction history
- 🚪 Exit the ATM session
- ❌ ATM blocks after 3 incorrect PIN attempts

---

## 🛠 Technologies Used

- Python 3
- Object-Oriented Programming (Classes & Objects)

---

## 📂 Project Structure

```
ATM_Project/
│
├── atm.py          # Main Python program
└── README.md       # Project documentation
```

---

## ▶️ How to Run

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run the program:

```bash
python atm.py
```

---

## 🔑 Default Login Credentials

The project uses a **hardcoded PIN** and starts with a user-entered balance.

| Item | Value |
|------|-------|
| ATM PIN | **1234** |
| Initial Balance | Entered by the user when the program starts |

### Example

```text
Enter balance: 10000
Enter ATM PIN: 1234
```

---

## 📋 ATM Menu

After successful login, the following options are available:

```
----- ATM MENU -----

1. Check Balance
2. Deposit
3. Withdraw
4. Transaction History
5. Exit
```

---

## 💻 Sample Output

```text
Enter balance: 10000

Enter ATM PIN: 1234
PIN Verified Successfully

----- ATM MENU -----

1. Check Balance
2. Deposit
3. Withdraw
4. Transaction History
5. Exit

Enter your choice: 2

Enter deposit amount: 5000

Amount Deposited Successfully
Updated Balance: 15000
```

---

## 📚 OOP Concepts Used

- Class
- Object
- Constructor (`__init__`)
- Instance Variables
- Methods
- Encapsulation

---

## 🔄 Workflow

1. User enters the initial balance.
2. User enters the ATM PIN.
3. PIN is verified.
4. If correct:
   - Access the ATM menu.
   - Perform transactions.
   - View transaction history.
5. If the PIN is incorrect three times:
   - ATM is blocked.
6. User exits the application.

---

## 🚀 Future Enhancements

- Multiple user accounts
- File handling for persistent data
- Database integration (MySQL)
- PIN change option
- Fund transfer
- Account creation
- Transaction timestamps
- Exception handling for invalid inputs
- Interest calculation
- Daily withdrawal limits

---

## 🎯 Learning Outcomes

This project helps in understanding:

- Python programming fundamentals
- Object-Oriented Programming (OOP)
- Loops and conditional statements
- Lists for storing transaction history
- User input handling
- Menu-driven console applications

---

## 👩‍💻 Author

**Sai Pavani Mangala**

---

## 📄 License

This project is created for educational and learning purposes.
