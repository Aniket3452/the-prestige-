# Cipher - Logic Breakdown

Here is a quick rundown of how the math actually works inside the script. 

## The Core Idea
Instead of using ASCII numbers which can get a bit messy, I just defined a simple string `ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"`. Everything is based on finding the index (position) of a letter in that string. 'A' is 0, 'B' is 1, all the way to 'Z' which is 25.

## Encryption Math
When you type a message, the script loops through it letter by letter. 
1. It finds the message letter's position in the alphabet.
2. It looks at the current letter of the secret keyword (`KEY`) and finds its position in the alphabet. That position number becomes our "shift" value.
3. It adds the two numbers together.
4. To prevent the final number from going past 25 (since there are only 26 letters), I used the modulo operator `% 26`. This forces it to wrap back around to 'A' if it goes over 'Z'.
5. It grabs the newly encrypted letter from the alphabet string using that final number.

## Decryption Math
Decryption is the exact same logic, just in reverse. Instead of adding the keyword's shift value, the script subtracts it: `(cipher_index - shift) % 26`.

## Handling the Keyword Loop
The keyword is usually way shorter than the actual message. To fix this, there is a `key_index` tracker. Every time the script successfully encrypts or decrypts a letter, it moves to the next letter in the keyword. If it reaches the end of the keyword, doing `(key_index + 1) % len(KEY)` forces it to loop right back to the first letter.

## Ignoring Symbols
If a character isn't in the A-Z alphabet (like a space, a comma, or a number), the script just drops it directly into the final text as-is. It also pauses the keyword tracker so the alignment doesn't get messed up.
