ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KEY = "avarakadabara"


def encrypt(plaintext):
    encrypted_text = ""
    key_index = 0
    
    for char in plaintext:
        char_upper = char.upper()
        
        if char_upper in ALPHABET:
            key_char = KEY[key_index].upper()
            shift = ALPHABET.find(key_char)
            
            plain_index = ALPHABET.find(char_upper)
            
            new_index = (plain_index + shift) % 26
            
            new_char = ALPHABET[new_index]
            
            if char.islower():
                encrypted_text = encrypted_text + new_char.lower()
            else:
                encrypted_text = encrypted_text + new_char.upper()
            
            key_index = (key_index + 1) % len(KEY)
            
        else:
            encrypted_text = encrypted_text + char
            
    return encrypted_text


def decrypt(ciphertext):
    decrypted_text = ""
    key_index = 0
    
    for char in ciphertext:
        char_upper = char.upper()
        
        if char_upper in ALPHABET:
            key_char = KEY[key_index].upper()
            shift = ALPHABET.find(key_char)
            
            cipher_index = ALPHABET.find(char_upper)
            
            new_index = (cipher_index - shift) % 26
            
            new_char = ALPHABET[new_index]
            
            if char.islower():
                decrypted_text = decrypted_text + new_char.lower()
            else:
                decrypted_text = decrypted_text + new_char.upper()
                
            key_index = (key_index + 1) % len(KEY)
            
        else:
            decrypted_text = decrypted_text + char
            
    return decrypted_text


print("--- Vigenère Cipher Program ---")
print(f"Using keyword: {KEY}\n")

choice = input("Do you want to (e)ncrypt or (d)ecrypt? ")
message = input("Enter your message: ")

if choice.lower().startswith('e'):
    coded_message = encrypt(message)
    print(f"\nEncrypted code: {coded_message}")
    
elif choice.lower().startswith('d'):
    secret_message = decrypt(message)
    print(f"\nDecrypted text: {secret_message}")
    
else:
    print("Invalid choice. Please run the program again and enter 'e' or 'd'.")
