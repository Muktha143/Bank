from os import name
import sqlite3
from functions import set_pin, acc_creation,check_balance,withdraw,deposit,acc_transfer
# # from decorator import time_delay
# # from encrption import verify_pin

connect = sqlite3.connect('Bank.db')
cursor = connect.cursor()

# # # Ensure Accounts table exists and has a nominee column
# First, either drop the existing table and recreate it:
cursor.execute("DROP TABLE IF EXISTS Accounts")  # COMMENT THIS OUT AFTER FIRST RUN

# Then create with consistent column names
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Accounts(
        name varchar(20) not null,
        acc_number varchar(11) primary key, 
        gender varchar(10) not null,
        mobile varchar(10) unique, 
        aadhar varchar(12) unique,  
        address varchar(100) not null,
        mail varchar(50) not null,
        bod date not null,
        acc_type varchar(20) not null,
        balance decimal(10,2) not null,  
        nominee varchar(50),
        pin varchar(4) default '0000'  
    )
''')

print('Table created successfully')
connect.commit()

# CORRECTED INSERT STATEMENTS:

# Insert 1 - Fixed format with correct column names
cursor.execute('''
    INSERT INTO Accounts 
    (name, acc_number, gender, mobile, aadhar, address, mail, bod, acc_type, balance, nominee, pin) 
    VALUES 
    (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
''', ('nandhu', '1234567890', 'male', '9876543210', '123456789012', 
     'no 123,street name,city', 'sarinandhu8@gmail.com', '2003-12-24', 
     'savings', 10000.00, 'nandhini', '1234'))

# Insert 2 - Fixed with correct column names
cursor.execute('''
    INSERT INTO Accounts 
    (name, acc_number, gender, mobile, aadhar, address, mail, bod, acc_type, balance, nominee, pin) 
    VALUES 
    (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
''', ('sai', '38550641821', 'male', '7075506143', '742910512333', 
     'Amalapuram', 'sai123@gmail.com', '2003-08-12', 
     'saving', 0.00, 'none', '0000'))

# Insert 3 - Fixed with correct column names
cursor.execute('''
    INSERT INTO Accounts 
    (name, acc_number, gender, mobile, aadhar, address, mail, bod, acc_type, balance, nominee, pin) 
    VALUES 
    (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
''', ('sanjay', '38550641822', 'male', '9293988292', '729410512333', 
     'mamidikudhuru', 'sanjayyalla@gmail.com', '2003-10-23', 
     'saving', 0.00, 'none', '0000'))

connect.commit()
print("Sample data inserted successfully")

# UNCOMMENT THE MENU LOOP
while True:
    print("*"*10,"welcome to my Bank","*"*8)
    op=int(input("select the option \n1. Create account \n2. Set pin \n3. Check balance \n4. Withdraw \n5. Deposit \n6. Account transfer \n7. Exit\n"))
    if op==1:
        name=input("Enter the the Name of Accountant:")
        a=int(input("Enter the gender \n1)Male\n2)Female \n"))
        if a==1:
            gender="Male"
        elif a==2:
            gender="Female"
        else:
            gender="other"
        mobile=input("Enter the Mobile Number:")  # Keep as string
        aadhar=input("Enter the Aadhar Number:")  # Keep as string
        address=input("Enter the Address:")
        mail=input("Enter the Mail:")
        dob=input("Enter the Date of Birth: EX'YYYY-MM-DD'")
        acc_type=input("Enter the Account Type:1)Saving Account \n2)Current Account\n3)joint Account\n")
        if acc_type=="1":
            acc_type="Saving Account"
        elif acc_type=="2":
            acc_type="Current Account"
        else:
            acc_type="Joint Account"
        nomine_name=input("Enter the Nominee Name:")
        acc_creation(name, gender, mobile, aadhar, address, mail, dob, acc_type, nomine_name)
    elif op==2:
        acc=input("Enter the Account Number:")  # Keep as string
        mobile=input("Enter the Mobile Number:")  # Keep as string
        aadhar=input("Enter the Aadhar Number:")  # Keep as string
        pin=input("Enter the new Pin:")  # Keep as string
        set_pin(acc, pin, mobile, aadhar)
    elif op==3:
        acc=input("Enter the Account Number:")  # Keep as string
        pin=input("Enter the Pin:")  # Keep as string
        check_balance(acc, pin)
    elif op==4:
        acc=input("Enter the Account Number:")  # Keep as string
        amount=float(input("Enter the Amount to Withdraw:"))
        pin=input("Enter the Pin:")  # Keep as string
        withdraw(acc, amount, pin)
    elif op==5:
        acc=input("Enter the Account Number:")  # Keep as string
        amount=float(input("Enter the Amount to Deposit:"))
        pin=input("Enter the Pin:")  # Keep as string
        deposit(acc, amount, pin)
    elif op==6:
        from_acc=input("Enter the From Account Number:")  # Keep as string
        to_acc=input("Enter the To Account Number:")  # Keep as string
        amount=float(input("Enter the Amount to Transfer:"))
        pin=input("Enter the Pin:")  # Keep as string
        acc_transfer(from_acc, to_acc, amount, pin) 
    elif op==7:
        print("Thank you for using our services. Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")