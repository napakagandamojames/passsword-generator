import secrets
import string

try:
    import pyperclip
except ImportError:
    pyperclip = None


def generate_password(length, use_letters, use_digits, use_symbols):
    pools = []

    if use_letters:
        pools.append(string.ascii_letters)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(string.punctuation)

    if not pools:
        raise ValueError("You must choose at least one character type.")

    if length < len(pools):
        raise ValueError("Length is too short for the chosen character types.")

    characters = "".join(pools)

    password_chars = [secrets.choice(pool) for pool in pools]

    for _ in range(length - len(pools)):
        password_chars.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)


def ask_length():
    while True:
        answer = input("Password length: ")
        if answer.isdigit() and int(answer) > 0:
            return int(answer)
        print("Please enter a whole number greater than 0.")


def ask_yes_no(question):
    while True:
        answer = input(question + " (y/n): ").lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Please type y or n.")


def copy_to_clipboard(text):
    if pyperclip is None:
        print("(Install pyperclip to enable copying: pip install pyperclip)")
        return
    pyperclip.copy(text)
    print("Copied to clipboard!")


def main():
    print("=== Password Generator ===")

    while True:
        length = ask_length()
        use_letters = ask_yes_no("Include letters?")
        use_digits = ask_yes_no("Include numbers?")
        use_symbols = ask_yes_no("Include symbols?")

        try:
            password = generate_password(length, use_letters, use_digits, use_symbols)
        except ValueError as error:
            print("Error:", error)
        else:
            print("Your password:", password)
            if ask_yes_no("Copy to clipboard?"):
                copy_to_clipboard(password)

        if not ask_yes_no("Generate another?"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()