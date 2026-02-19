import bcrypt

password = input("Enter password to hash: ")

password_bytes = password.encode('utf-8')

salt = bcrypt.gensalt()

hashed_password = bcrypt.hashpw(password_bytes, salt)

print("Original Password:", password)
print("Salt:", salt)
print("Hashed Password:", hashed_password)
