
# 🔐 Caesar Cipher Encryption & Decryption in Python

This Python program implements a **Caesar Cipher**, one of the simplest and most widely known encryption techniques.  
It allows you to **encrypt** and **decrypt** messages using a specified shift value.

---

## 🧠 What is Caesar Cipher?

The Caesar Cipher works by **shifting each letter** in the message by a fixed number of positions in the alphabet.

For example, with a shift of 3:
```

Plaintext:  HELLO
Ciphertext: KHOOR

````
Each letter is replaced by the one that comes **3 places after it** in the alphabet.

---

## ⚙️ How the Program Works

1. The program first asks whether you want to:
   - **Encrypt** a message, or  
   - **Decrypt** a message.

2. You then enter:
   - The **text** (word or sentence).
   - The **shift value** (number of positions to move in the alphabet).

3. The program will:
   - Convert your input text to **uppercase**.
   - Perform the shift operation.
   - Display the **encrypted** or **decrypted** text.

4. After the operation, you can:
   - Enter `'yes'` to perform another operation, or  
   - Enter `'no'` to exit the program.

---

## 💻 Code Explanation

```python
Alphabet=['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
          'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

def encryption(plain_text,shift_key):
    chiper_text=""
    plain_text=plain_text.upper()
    for char in plain_text:
        position = Alphabet.index(char)
        new_position= (position+shift_key)%26
        chiper_text+=Alphabet[new_position]
    print(f"this is the encrypted text {chiper_text}")

def decryption(plain_text,shift_key):
    dechiper_text=""
    plain_text=plain_text.upper()
    for char in plain_text:
        position = Alphabet.index(char)
        new_position= (position-shift_key)%26
        dechiper_text+=Alphabet[new_position]
    print(f"this is the decrypted text {dechiper_text}")

code=False
while not code:
    chiper=input("type 'encrypt' for encryption and 'decrypt' for decryption:")
    text=input("Enter the text :")
    shift=int(input("Enter the shift dight :"))
    if chiper=="encrypt":
        encryption(plain_text=text,shift_key=shift)
    elif chiper=="decrypt":
        decryption(plain_text=text,shift_key=shift)
    call=input("Enter 'yes' to start again or 'no' to stop :")
    if call=="no":
        code=True
        print("Have a nice day ..\nbye!!")
````

---

## 🧩 Example Run

```
type 'encrypt' for encryption and 'decrypt' for decryption: encrypt
Enter the text : HELLO
Enter the shift digit : 3
this is the encrypted text KHOOR

Enter 'yes' to start again or 'no' to stop : no
Have a nice day ..
bye!!
```

---

## ⚠️ Limitations

* Works only for **uppercase English letters (A–Z)**.
* Does **not handle spaces or special characters** — using them will cause an error.
* You can extend it to support lowercase letters or ignore non-alphabetic characters.

---

## 🚀 Future Improvements

* Add support for lowercase and spaces.
* Handle symbols and numbers gracefully.
* Create a GUI version using Tkinter or a web app using Flask.

---

## 🧑‍💻 Author

**Created by:** Satwik Kalamati
**Language:** Python
**Concepts Used:** Loops, Functions, Lists, Modular Arithmetic

---

```

---