import random
import string
WORDS = [
    "PYTHON",
    "SECRET",
    "AGENT",
    "CRYPTO",
    "PASSWORD",
    "NETWORK",
    "SERVER",
    "BLOCKCHAIN",
    "HASH",
    "SECURITY",
    "FIREWALL",
    "MESSAGE",
    "ENCRYPTION"
]
KEYS = [
    "KEY",
    "CODE",
    "LOCK",
    "PASS",
    "XOR",
    "BYTE"
]
def xor_encrypt(message, key):
    encrypted = []
    for i, char in enumerate(message):
        key_char = key[i % len(key)]
        encrypted_value = (ord(char)^ord(key_char))
        encrypted.append(encrypted_value)
    return encrypted

def xor_decrypt(numbers, key):
    decrypted = ""
    for i, number in enumerate(numbers):
        key_char = key[i % len(key)]
        original = (number^ord(key_char))
        decrypted += chr(original)
    return decrypted

def format_bytes(numbers):
    return " ".join(str(number)for number in numbers)

def random_word():
    return random.choice(WORDS)

def random_key():
    return random.choice(KEYS)

def generate_question():
    question_type = random.choice(["concept","decrypt"])
    if question_type == "concept":
        return {
            "type": "XOR",
            "question":
            "Why is XOR useful for encryption?",
            "choices":
            [
                "It uses images",
                "The same key can encrypt and decrypt",
                "It creates passwords automatically",
                "It makes files smaller"
            ],

            "answer": 1,

            "explanation":
            "XOR is reversible because applying the same key twice restores the original data."

        }
    message = random_word()
    key = random_key()
    encrypted = xor_encrypt(message,key)
    choices = [message,random_word(),random_word(),random_word()]
    random.shuffle(choices)
    return {
        "type": "XOR",
        "question":
        f"Decrypt this XOR message.\n\n"
        f"Data: {format_bytes(encrypted)}\n"
        f"Key: {key}",
        "choices": choices,
        "answer":
        choices.index(message),
        "explanation":
        "XOR encryption uses the same operation for encryption and decryption."
    }


if __name__ == "__main__":

    print("=" * 50)
    print("XOR CRYPTO TEST")
    print("=" * 50)


    message = "HELLO"

    key = "KEY"


    encrypted = xor_encrypt(
        message,
        key
    )


    print("\nOriginal:")
    print(message)


    print("\nKey:")
    print(key)


    print("\nEncrypted:")
    print(
        format_bytes(encrypted)
    )


    decrypted = xor_decrypt(
        encrypted,
        key
    )


    print("\nDecrypted:")
    print(decrypted)