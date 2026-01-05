import random
import string

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

random.shuffle(key)

#Encrypt The message
def encrypt(message):
    encrypted_message = ""
    for letter in message:
        index = chars.index(letter)
        encrypted_message += key[index]
    return encrypted_message

#Decrypt The message
def decrypt(encrypted_message):
    decrypted_message = ""
    for letter in encrypted_message:
        index = key.index(letter)
        decrypted_message += chars[index]
    return decrypted_message

message = input("Enter The Message You Want To Encrypt: ")
encrypted_message = encrypt(message)
print(f"Encrypted Message is: {encrypted_message}")
print("Your Message is Encrypted and Safe Now.")

q = input("Do You want to Decrypt the Message? (y/n): ").lower()
if q == "y":
    decrypted_message = decrypt(encrypted_message)
    print(f"Decrypted Message is: {decrypted_message}")
else:
    print("Okay, Stay Safe!")

