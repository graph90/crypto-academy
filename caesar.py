import random
import string

WORDS = [
    "PYTHON", "SECRET", "AGENT", "MISSION", "CRYPTO",
    "ENCRYPT", "DECRYPT", "PUZZLE", "HACKER", "SECURE",
    "PASSWORD", "NETWORK", "MESSAGE", "CIPHER", "BINARY",
    "ALGORITHM", "FIREWALL", "KEYBOARD", "DATABASE",
    "SERVER", "INTEGER", "BOOLEAN", "VARIABLE",
    "FUNCTION", "OBJECT", "LOOP", "STRING", "MODULE"
]
PHRASES = [
    "HELLO AGENT",
    "MISSION COMPLETE",
    "THE PASSWORD IS SAFE",
    "PYTHON IS FUN",
    "KEEP YOUR KEYS SECRET",
    "ENCRYPT YOUR DATA",
    "DEFEND THE SERVER",
    "WELCOME TO CRYPTO ACADEMY",
    "NEVER SHARE YOUR PASSWORD",
    "PRACTICE MAKES PERFECT",
    "KEEP LEARNING",
    "YOU FOUND THE MESSAGE",
    "CRYPTOGRAPHY IS AWESOME"
]
def encrypt(text, shift):
    result = ""
    for char in text.upper():
        if char in string.ascii_uppercase:
            position = ord(char) - ord("A")
            position = (position + shift) % 26
            result += chr(position + ord("A"))
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

def random_shift():
    return random.randint(1, 25)


def random_word():
    return random.choice(WORDS)


def random_phrase():
    return random.choice(PHRASES)

def generate_choices(correct_answer):
    choices = {correct_answer}
    while len(choices) < 4:
        if " " in correct_answer:
            choices.add(random_phrase())
        else:
            choices.add(random_word())
    choices = list(choices)
    random.shuffle(choices)
    return choices, choices.index(correct_answer)

def generate_question():
    use_phrase = random.choice([True, False])
    if use_phrase:
        plaintext = random_phrase()
    else:
        plaintext = random_word()
    shift = random_shift()
    ciphertext = encrypt(plaintext, shift)
    choices, answer = generate_choices(plaintext)
    return {
        "type": "Caesar",
        "plaintext": plaintext,
        "ciphertext": ciphertext,
        "shift": shift,
        "choices": choices,
        "answer": answer
    }

if __name__ == "__main__":
    print("=" * 50)
    print("CAESAR CIPHER TEST")
    print("=" * 50)
    question = generate_question()
    print(f"\nShift: {question['shift']}")
    print(f"Ciphertext: {question['ciphertext']}")
    print("\nChoices:\n")
    letters = ["A", "B", "C", "D"]
    for i, choice in enumerate(question["choices"]):
        print(f"{letters[i]}) {choice}")
    print(f"\nCorrect Answer: {letters[question['answer']]}")
    print(f"Plaintext: {question['plaintext']}")
    print("\nEncryption Test")
    print("-" * 50)
    sample = "HELLO WORLD"
    encrypted = encrypt(sample, 3)
    decrypted = decrypt(encrypted, 3)
    print("Original :", sample)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)