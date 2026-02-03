HISTORY_FILE = "history.txt"


# ---------- Show History ----------
def show_history():
    try:
        with open(HISTORY_FILE, 'r') as file:
            lines = file.readlines()

        if len(lines) == 0:
            print("No history found!")
        else:
            for line in reversed(lines):
                print(line.strip())

    except FileNotFoundError:
        print("No history found!")


# ---------- Clear History ----------
def history_clear():
    with open(HISTORY_FILE, 'w'):
        pass
    print("History cleared!")


# ---------- Save History ----------
def save_to_history(user_input, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(user_input + " = " + str(result) + "\n")


# ---------- Calculator ----------
def calculate(user_input):
    parts = user_input.split()

    if len(parts) != 3:
        print("Invalid format. Use like: 3 + 2")
        return

    num1 = float(parts[0])
    oprn = parts[1]
    num2 = float(parts[2])

    if oprn == '+':
        result = num1 + num2

    elif oprn == '-':
        result = num1 - num2

    elif oprn == '*':
        result = num1 * num2

    elif oprn == '/':
        if num2 == 0:
            print("Cannot divide by zero")
            return
        result = num1 / num2

    else:
        print("Use valid operator (+ - * /)")
        return

    # Remove .0 if integer
    if result == int(result):
        result = int(result)

    print("Result:", result)
    save_to_history(user_input, result)


# ---------- Main Program ----------
def main():
    print("\n---- SIMPLE CALCULATOR ----")
    print("Commands: history | clear | exit")
    print("Format: number operator number (Example: 3 + 2)\n")

    while True:
        user_input = input("Enter calculation or command: ").strip().lower()

        if not user_input:
            print("Please enter something.")
            continue

        if user_input == "exit":
            print("Goodbye 👋")
            break

        elif user_input == "history":
            show_history()

        elif user_input == "clear":
            history_clear()

        else:
            calculate(user_input)


# ---------- Run Program ----------
if __name__ == "__main__":
    main()
