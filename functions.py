import sqlite3
from decorator import time_delay
from expections import InvalidAadhar, InvalidMobile, AccountNotFound, IncorrectPin, InsufficientBalance, InvalidAmount

connect = sqlite3.connect('Bank.db')
cursor = connect.cursor()

def acc_number():
    cursor.execute("SELECT MAX(acc_number) FROM Accounts")
    data = cursor.fetchone()
    if data[0] is None:
        return '10000000001'  
    else:
        return str(int(data[0]) + 1)  

def acc_creation(name, gender, mobile, aadhar, address, mail, dob, acc_type, nominee_name):
    # Validate inputs (basic checks)
    if len(mobile) != 10 or not mobile.isdigit():
        raise InvalidMobile("Mobile number must be 10 digits.")
    if len(aadhar) != 12 or not aadhar.isdigit():
        raise InvalidAadhar("Aadhar number must be 12 digits.")
    
    acc_num = acc_number()
    
    cursor.execute(f"""
        INSERT INTO Accounts 
        (name, acc_number, gender, mobile, aadhar, address, mail, bod, acc_type, balance, nominee, pin) 
        VALUES 
        ('{name}', '{acc_num}', '{gender}', '{mobile}', '{aadhar}', '{address}', '{mail}', '{dob}', '{acc_type}', 0.00, '{nominee_name}', '0000')
    """)
    connect.commit()
    print(f"Account created successfully. Account Number: {acc_num}")
@time_delay
def set_pin(acc, pin, mobile, aadhar):
    cursor.execute("SELECT * FROM Accounts WHERE acc_number = ? AND mobile = ? AND aadhar = ?", (acc, mobile, aadhar))
    if not cursor.fetchone():
        raise AccountNotFound("Account not found or details do not match.")
    
    from encrption import encrypt
    hashed_pin = encrypt(pin)
    cursor.execute("UPDATE Accounts SET pin = ? WHERE acc_number = ?", (hashed_pin, acc))
    connect.commit()
    print("PIN set successfully.")

def check_balance(acc, pin):
    from encrption import encrypt
    hashed_pin = encrypt(pin)
    cursor.execute("SELECT balance FROM Accounts WHERE acc_number = ? AND pin = ?", (acc, hashed_pin))
    data = cursor.fetchone()
    if not data:
        raise IncorrectPin("Incorrect PIN or account not found.")
    print(f"Your balance is: {data[0]}")

@time_delay
def withdraw(acc, amount, pin):
    if amount <= 0:
        raise InvalidAmount("Amount must be positive.")
    from encrption import encrypt
    hashed_pin = encrypt(pin)
    cursor.execute("SELECT balance FROM Accounts WHERE acc_number = ? AND pin = ?", (acc, hashed_pin))
    data = cursor.fetchone()
    if not data:
        raise IncorrectPin("Incorrect PIN or account not found.")
    if data[0] < amount:
        raise InsufficientBalance("Insufficient balance.")
    new_balance = data[0] - amount
    cursor.execute("UPDATE Accounts SET balance = ? WHERE acc_number = ?", (new_balance, acc))
    connect.commit()
    print(f"Withdrawal successful. New balance: {new_balance}")

@time_delay
def deposit(acc, amount, pin):
    if amount <= 0:
        raise InvalidAmount("Amount must be positive.")
    from encrption import encrypt
    hashed_pin = encrypt(pin)
    cursor.execute("SELECT balance FROM Accounts WHERE acc_number = ? AND pin = ?", (acc, hashed_pin))
    data = cursor.fetchone()
    if not data:
        raise IncorrectPin("Incorrect PIN or account not found.")
    new_balance = data[0] + amount
    cursor.execute("UPDATE Accounts SET balance = ? WHERE acc_number = ?", (new_balance, acc))
    connect.commit()
    print(f"Deposit successful. New balance: {new_balance}")

@time_delay
def acc_transfer(from_acc, to_acc, amount, pin):
    if amount <= 0:
        raise InvalidAmount("Amount must be positive.")
    from encrption import encrypt
    hashed_pin = encrypt(pin)
    # Check sender
    cursor.execute("SELECT balance FROM Accounts WHERE acc_number = ? AND pin = ?", (from_acc, hashed_pin))
    from_data = cursor.fetchone()
    if not from_data:
        raise IncorrectPin("Incorrect PIN or sender account not found.")
    if from_data[0] < amount:
        raise InsufficientBalance("Insufficient balance.")
    # Check receiver
    cursor.execute("SELECT balance FROM Accounts WHERE acc_number = ?", (to_acc,))
    to_data = cursor.fetchone()
    if not to_data:
        raise AccountNotFound("Receiver account not found.")
    # Perform transfer
    new_from_balance = from_data[0] - amount
    new_to_balance = to_data[0] + amount
    cursor.execute("UPDATE Accounts SET balance = ? WHERE acc_number = ?", (new_from_balance, from_acc))
    cursor.execute("UPDATE Accounts SET balance = ? WHERE acc_number = ?", (new_to_balance, to_acc))
    connect.commit()
    print(f"Transfer successful. Your new balance: {new_from_balance}")