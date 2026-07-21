The idea for this project actually came from watching Christopher Nolan's The Prestige. In the movie, the rival magicians use complex ciphers based on secret keywords to encode their magic tricks and journals so no one else can steal their methods. I wanted to see if I could recreate the exact type of encryption they used to hide their secrets, which led me to building this Vigenère cipher script.

# Vigenère Cipher Script

A simple Python script I put together to encrypt and decrypt secret messages using a custom keyword. Instead of a basic shift cipher where every letter moves by the exact same amount, this uses a Vigenère cipher, meaning the shift changes based on the letters of the keyword.

## How it works

The script has a preset alphabet and a hardcoded secret keyword (`avarakadabara`). When you run it, it asks if you want to encrypt or decrypt. 

If you encrypt, it takes your message, applies the math to scramble the letters based on the keyword, and spits out the cipher. If you decrypt, it does the exact reverse to get the original message back. It smartly ignores spaces, numbers, and symbols so the formatting doesn't break.

## How to run it

1. Make sure Python is installed on your machine.
2. Open up your terminal or command prompt.
3. Run the script:
   ```bash
   python CRPTO.py
   ```
4. Type `e` to encrypt or `d` to decrypt, then type out your message.
