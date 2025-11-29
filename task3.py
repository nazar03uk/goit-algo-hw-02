def check_brackets(sequence: str) -> str:
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in sequence:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != pairs[ch]:
                return "Несиметрично"
            stack.pop()

    return "Симетрично" if not stack else "Несиметрично"


if __name__ == "__main__":
    s = input("Введіть послідовність дужок: ")
    print(check_brackets(s))
