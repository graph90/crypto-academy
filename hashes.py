import random
import hashlib
WORDS = [
    "PASSWORD",
    "PYTHON",
    "CRYPTO",
    "AGENT",
    "SECRET",
    "BLOCKCHAIN",
    "DATABASE",
    "SECURITY",
    "NETWORK",
    "FIREWALL",
    "ENCRYPTION",
    "HASH",
    "BITCOIN",
    "SERVER",
    "ALGORITHM"
]
def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()

def short_hash(text):
    return sha256(text)[:12]

def demonstrate_avalanche(text):
    original = sha256(text)
    changed = sha256(text + "!")
    return {"original": original,"changed": changed}

def random_word():
    return random.choice(WORDS)

def generate_question():
    question_type = random.choice(["identify","match","change"])
    if question_type == "identify":
        word = random_word()
        hashed = short_hash(word)
        choices = [word,random_word(),random_word(),random_word()]
        if word not in choices:
            choices[0] = word
        random.shuffle(choices)
        return {
            "type": "SHA256",
            "question":
            f"Which input creates this hash?\n\n{hashed}",
            "choices": choices,
            "answer": choices.index(word),
            "explanation":
            "A hash is deterministic. The same input always produces the same hash."
        }
    elif question_type == "change":
        return {"type": "Hash Concept","question":"What happens when one character changes in a SHA256 hash?","choices":["The hash stays almost identical","The hash completely changes","The hash becomes shorter","The hash can be reversed"],"answer": 1,"explanation":"SHA256 has an avalanche effect. Tiny changes create very different hashes."}
    else:
        return {"type": "Hash Concept","question":"Can you normally decrypt a SHA256 hash back into the original text?","choices":["Yes, with a password","Yes, with a private key","No, hashing is one-way","Only with Caesar cipher"],"answer": 2,"explanation":"Hashes are designed to be one-way functions."}

if __name__ == "__main__":

    print("=" * 50)
    print("HASH TEST")
    print("=" * 50)


    word = "PASSWORD"


    print(
        "\nInput:"
    )

    print(word)


    print(
        "\nSHA256:"
    )

    print(
        sha256(word)
    )


    print(
        "\nShort hash:"
    )

    print(
        short_hash(word)
    )


    print(
        "\nAvalanche example:"
    )


    example = demonstrate_avalanche(
        word
    )


    print(
        "Original:",
        example["original"][:20]
    )

    print(
        "Changed:",
        example["changed"][:20]
    )