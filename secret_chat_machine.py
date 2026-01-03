import random
import string


def encode_word(word: str) -> str:
    if len(word) >= 3:
        shifted = word[1:] + word[0]
        prefix = ''.join(random.choice(string.ascii_lowercase) for _ in range(3))
        suffix = ''.join(random.choice(string.ascii_lowercase) for _ in range(3))
        return f"{prefix}{shifted}{suffix}"
    return word[::-1]


def decode_word(word: str) -> str:
    if len(word) < 3:
        return word[::-1]
    trimmed = word[3:-3]
    return trimmed[-1] + trimmed[:-1]


def main():
    print("Welcome to Secret Chat Machine")
    print("1. Encode")
    print("2. Decode")

    choice = input("Enter your choice (1 or 2): ").strip()
    message = input("Enter your message: ").strip()

    words = message.split()

    if choice == "1":
        result = [encode_word(word) for word in words]
    elif choice == "2":
        result = [decode_word(word) for word in words]
    else:
        print("Invalid choice")
        return

    print("Result:", " ".join(result))


if __name__ == "__main__":
    main()
