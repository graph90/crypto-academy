import random
import string
WORDS = [
    "PYTHON",
    "SECRET",
    "AGENT",
    "MISSION",
    "CRYPTO",
    "ENCRYPT",
    "DECRYPT",
    "PUZZLE",
    "HACKER",
    "SECURE",
    "PASSWORD",
    "NETWORK",
    "MESSAGE",
    "CIPHER",
    "BINARY",
    "ALGORITHM",
    "FIREWALL",
    "SERVER"
]
PHRASES = [
    "HELLO AGENT",
    "MISSION COMPLETE",
    "THE PASSWORD IS SAFE",
    "KEEP YOUR KEYS SECRET",
    "ENCRYPT YOUR DATA",
    "WELCOME TO CRYPTO ACADEMY",
    "PRACTICE MAKES PERFECT",
    "YOU FOUND THE MESSAGE"
]
KEYS = [
    "KEY",
    "CODE",
    "CRYPTO",
    "LOCK",
    "SECRET",
    "BYTE"
]
def clean_key(key):
    return "".join(
        c for c in key.upper()
        if c in string.ascii_uppercase
    )

def encrypt(text, key):
    key = clean_key(key)
    result = ""
    key_index = 0
    for char in text.upper():
        if char in string.ascii_uppercase:
            text_value = (ord(char) - ord("A"))
            key_value = (ord(key[key_index % len(key)]) - ord("A"))
            encrypted = (text_value+key_value) % 26
            result += chr(encrypted + ord("A"))
            key_index += 1
        else:
            result += char
    return result

def decrypt(text, key):
    key = clean_key(key)
    result = ""
    key_index = 0
    for char in text.upper():
        if char in string.ascii_uppercase:
            text_value = (ord(char)-ord("A"))
            key_value = (ord(key[key_index % len(key)])-ord("A"))
            decrypted = (text_value-key_value) % 26
            result += chr(decrypted + ord("A"))
            key_index += 1
        else:
            result += char
    return result

def random_key():
    return random.choice(KEYS)

def random_word():
    return random.choice(WORDS)

def random_phrase():
    return random.choice(PHRASES)

def generate_choices(correct):
    choices = {correct}
    while len(choices) < 4:
        if " " in correct:
            choices.add(random_phrase())
        else:
            choices.add(random_word())
    choices = list(choices)
    random.shuffle(choices)
    return (choices,choices.index(correct))

def generate_question():
    use_phrase = random.choice([True, False])
    if use_phrase:
        plaintext = random_phrase()
    else:
        plaintext = random_word()
    key = random_key()
    ciphertext = encrypt(plaintext,key)
    choices, answer = generate_choices(plaintext)
    return {
        "type": "Vigenere",
        "plaintext": plaintext,
        "ciphertext": ciphertext,
        "key": key,
        "choices": choices,
        "answer": answer,
        "explanation":
        "Vigenere uses a repeating key to create multiple Caesar shifts."
    }



# --------------------------------------------------
# DEMO
# --------------------------------------------------

if __name__ == "__main__":

    print("=" * 50)
    print("VIGENERE CIPHER TEST")
    print("=" * 50)


    message = "HELLO"

    key = "KEY"


    encrypted = encrypt(
        message,
        key
    )


    decrypted = decrypt(
        encrypted,
        key
    )


    print("\nOriginal:")
    print(message)


    print("\nKey:")
    print(key)


    print("\nEncrypted:")
    print(encrypted)


    print("\nDecrypted:")
    print(decrypted)


    print("\nPuzzle Example")

    question = generate_question()


    print(
        "\nCipher:",
        question["ciphertext"]
    )

    print(
        "Key:",
        question["key"]
    )

    print(
        "Answer:",
        question["plaintext"]
    )