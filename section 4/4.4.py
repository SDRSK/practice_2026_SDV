from Crypto.Cipher import AES
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes


message = "Привіт, це тестове повідомлення!"
hash_object = SHA256.new(message.encode('utf-8'))
print("Хеш SHA-256:", hash_object.hexdigest())

key = get_random_bytes(16) 
cipher = AES.new(key, AES.MODE_EAX)
nonce = cipher.nonce
ciphertext, tag = cipher.encrypt_and_digest(message.encode('utf-8'))
print("AES зашифровано:", ciphertext)

cipher_dec = AES.new(key, AES.MODE_EAX, nonce=nonce)
decrypted = cipher_dec.decrypt(ciphertext)
print("AES розшифровано:", decrypted.decode('utf-8'))

key_pair = RSA.generate(2048)
public_key = key_pair.publickey()

hash_msg = SHA256.new(message.encode('utf-8'))

signature = pkcs1_15.new(key_pair).sign(hash_msg)
print("Цифровий підпис створено:", signature.hex()[:64], "...")

try:
    pkcs1_15.new(public_key).verify(hash_msg, signature)
    print("Підпис дійсний ✅")
except (ValueError, TypeError):
    print("Підпис недійсний ❌")
