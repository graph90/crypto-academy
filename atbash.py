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
    "SERVER",
    "DATABASE",
    "FUNCTION",
    "VARIABLE"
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
    "PRACTICE MAKES PERFECT"
]
def encrypt(text):
    result = ""
    for char in text.upper():
        if char in string.ascii_uppercase:
            position = ord(char) - ord("A")
            reversed_position = (25 - position)
            result += chr(reversed_position + ord("A"))
        else:
            result += char
    return result

def decrypt(text):
    return encrypt(text)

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
    return (choices,choices.index(correct_answer))

def generate_question():
    use_phrase = random.choice([True, False])
    if use_phrase:
        plaintext = random_phrase()
    else:
        plaintext = random_word()
    ciphertext = encrypt(plaintext)
    choices, answer = generate_choices(plaintext)
    return {
        "type": "Atbash",
        "plaintext": plaintext,
        "ciphertext": ciphertext,
        "choices": choices,
        "answer": answer
    }

if __name__ == "__main__":

    print("=" * 50)
    print("ATBASH CIPHER TEST")
    print("=" * 50)


    question = generate_question()


    print(
        "\nEncrypted message:"
    )

    print(
        question["ciphertext"]
    )


    print(
        "\nChoices:"
    )


    letters = [
        "A",
        "B",
        "C",
        "D"
    ]


    for i, choice in enumerate(
        question["choices"]
    ):

        print(
            f"{letters[i]}) {choice}"
        )


    print(
        "\nCorrect:"
    )

    print(
        question["plaintext"]
    )


    print("\nEncryption Test")

    sample = "HELLO WORLD"


    encrypted = encrypt(sample)

    decrypted = decrypt(encrypted)


    print(
        "Original:",
        sample
    )

    print(
        "Encrypted:",
        encrypted
    )

    print(
        "Decrypted:",
        decrypted
    )