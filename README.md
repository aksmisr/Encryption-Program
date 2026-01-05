# Encryption Program (Python)

This is a simple Python-based encryption and decryption program that uses a character substitution technique to encode and decode messages.

The program generates a randomized key by shuffling characters and uses this key to encrypt and decrypt user-provided messages.

---

## Features

- Encrypts text using a substitution cipher
- Decrypts encrypted text back to the original message
- Supports:
  - Uppercase and lowercase letters
  - Numbers
  - Special characters
- Command-line based interface
- Beginner-friendly Python project

---

## Technologies Used

- Python 3
- Built-in libraries:
  - random
  - string

No external dependencies are required.

---

## Project Structure

Encryption-Program/
│
├── main.py
└── README.md

---

## How to Run the Program

1. Clone the repository:

    git clone https://github.com/aksmisr/Encryption-Program.git

2. Navigate to the project directory:

    cd Encryption-Program

3. Run the program:

    python main.py

---

## How It Works

1. A list of characters (letters, digits, and symbols) is created.
2. A shuffled version of this list acts as the encryption key.
3. Each character in the input message is replaced with a mapped character.
4. The same key is used to decrypt the message back to its original form.

Note:
The encryption key is generated randomly each time the program runs. Decryption works only during the same execution unless the key is stored.

---

## Example

Choose an option:
1. Encrypt
2. Decrypt

Enter message: Hello123!
Encrypted message: X@k9Pq#%

---

## Future Improvements

- Save and load encryption keys
- Encrypt and decrypt files
- Add a graphical user interface
- Improve security using stronger cryptographic methods

---

## Author

Aakash Mishra
GitHub: https://github.com/aksmisr

---

## License

This project is open-source and intended for educational purposes.
