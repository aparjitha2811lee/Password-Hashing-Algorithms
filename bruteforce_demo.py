import bcrypt

password = b"123"
hashed = bcrypt.hashpw(password, bcrypt.gensalt())

wordlist = [b"111", b"123", b"000", b"abc"]

for word in wordlist:
    if bcrypt.checkpw(word, hashed):
        print("Password cracked:", word.decode())
        break
    else:
        print("Tried:", word.decode())
