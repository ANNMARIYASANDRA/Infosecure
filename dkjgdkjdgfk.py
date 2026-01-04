from Crypto.Cipher import AES
import itertools
import string

# Example plaintext and ciphertext
plaintext = b'Hello,'
ciphertext = b'\x97\x85\xe2\xfc\xbb\x8b\x0e\xdf\x7f\x34\x62\x55\x09\x8b\x30\xdf'

# Brute force AES decryption function
def brute_force_aes(ciphertext, key_length):
    # Generate all possible keys
    possible_keys = itertools.product(string.printable.encode(), repeat=key_length)
    
    # Try each key
    for key in possible_keys:
        key = bytes(key)
        cipher = AES.new(key, AES.MODE_ECB)
        decrypted_text = cipher.decrypt(ciphertext)
        # Check if decryption succeeded
        if decrypted_text == plaintext:
            return key

# Try brute forcing with a key length of 6 bytes (48 bits)
key_length = 6
found_key = brute_force_aes(ciphertext, key_length)

if found_key:
    print("Key found:", found_key)
else:
    print("Key not found.")
