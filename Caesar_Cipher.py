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