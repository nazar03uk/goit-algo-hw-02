from collections import deque


def is_palindrome(text: str) -> bool:
    # робимо нечутливим до пробілів і регістру
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())

    d = deque(cleaned)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True


if __name__ == "__main__":
    s = input("Введіть рядок: ")

    if is_palindrome(s):
        print("Паліндром ✔")
    else:
        print("Не паліндром ✘")
