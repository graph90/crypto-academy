import random
import caesar
import atbash
import vigenere
import xor
import hashes
AVAILABLE_CIPHERS = ["Caesar","Atbash","Vigenere","XOR","SHA256"]

def unlocked_ciphers(player):
    return player.ciphers_unlocked

def random_cipher(player):
    unlocked = unlocked_ciphers(player)
    choices = []
    for cipher in unlocked:
        if cipher == "Caesar":
            choices += [cipher] * 5
        elif cipher == "Atbash":
            choices += [cipher] * 4
        elif cipher == "Vigenere":
            choices += [cipher] * 2
        elif cipher == "XOR":
            choices += [cipher] * 2
        elif cipher == "SHA256":
            choices += [cipher] * 3
    return random.choice(choices)

def get_question(player):
    cipher = random_cipher(player)
    if cipher == "Caesar":
        return caesar.generate_question()
    elif cipher == "Atbash":
        return atbash.generate_question()
    elif cipher == "Vigenere":
        return vigenere.generate_question()
    elif cipher == "XOR":
        return xor.generate_question()
    elif cipher == "SHA256":
        return hashes.generate_question()
    raise ValueError(f"Unknown cipher: {cipher}")

def difficulty(player):
    if player.level < 3:
        return "Easy"
    if player.level < 6:
        return "Medium"
    if player.level < 10:
        return "Hard"
    return "Expert"

def rewards(player):
    diff = difficulty(player)
    if diff == "Easy":
        return 20, 10
    if diff == "Medium":
        return 35, 20
    if diff == "Hard":
        return 50, 30
    return 75, 50

def print_question(question):
    print("\n" + "=" * 50)
    print(f"Cipher: {question['type']}")
    print("=" * 50)
    if "question" in question:
        print()
        print(question["question"])
    else:
        print("\nDecrypt this message:\n")
        print(question["ciphertext"])
    print()
    letters = ["A","B","C","D"]
    for i, choice in enumerate(question["choices"]):
        print(f"{letters[i]}) {choice}")
    print()
def check_answer(question, user_input):
    answers = {
        "A": 0,
        "B": 1,
        "C": 2,
        "D": 3
    }
    user_input = (user_input.strip().upper())
    if user_input not in answers:
        return False
    return(answers[user_input] == question["answer"])

def explanation(question):
    return question.get("explanation","Keep practicing!")

if __name__ == "__main__":
    from player import Player
    player = Player("Nathan")
    player.ciphers_unlocked = [
        "Caesar",
        "Atbash",
        "Vigenere",
        "XOR",
        "SHA256"
    ]
    question = get_question(
        player
    )
    print_question(
        question
    )
    guess = input(
        "Your answer (A-D): "
    )
    if check_answer(
        question,
        guess
    ):
        print(
            "\n✅ Correct!"
        )

        print(
            explanation(question)
        )

    else:

        print(
            "\n❌ Incorrect"
        )

        print(
            "Correct answer:",
            question["choices"][
                question["answer"]
            ]
        )