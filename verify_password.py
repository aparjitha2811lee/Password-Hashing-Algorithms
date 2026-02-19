import bcrypt

stored_hash = input("Enter stored hashed password: ").encode('utf-8')
user_password = input("Enter password to verify: ").encode('utf-8')

if bcrypt.checkpw(user_password, stored_hash):
    print("Password is correct")
else:
    print("Password is incorrect")
