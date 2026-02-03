import random

easy_words = [
    "apple", "train", "tiger", "money", "india",
    "table", "chair", "water", "bread", "plant",
    "light", "phone", "mouse", "clock", "river",
    "stone", "grass", "smile", "cloud", "house"
]

medium_words = [
    "python", "bottle", "monkey", "planet", "laptop",
    "rocket", "silver", "market", "forest", "camera",
    "pencil", "engine", "bridge", "castle", "window",
    "garden", "doctor", "school", "island", "wallet"
]

hard_words = [
    "elephant", "diamond", "umbrella", "computer", "mountain",
    "astronaut", "chocolate", "telephone", "adventure", "microscope",
    "architecture", "revolution", "electricity", "transparency", "responsibility",
    "communication", "environment", "international", "development", "imagination"
]


print("Hey welcome to password guessing game!")
print("Choose difficulty level : easy , medium or hard")

level = input("Enter difficulty: ").lower().strip()

# ---------- Difficulty Selection ----------
if level == "easy":
    secret = random.choice(easy_words)

elif level == "medium":
    secret = random.choice(medium_words)

elif level == "hard":
    secret = random.choice(hard_words)

else:
    print("Invalid choice, defaulting to easy level")
    secret = random.choice(easy_words)


# ---------- Game Start ----------
attempts = 0
max_attempts = 10   # Edge case protection (no infinite loop)

print("\nGuess the secret password")
print("Word length:", len(secret))
print("Type 'exit' to quit game\n")

while attempts < max_attempts:

    guess = input("Enter your guess: ").lower().strip()

    # ---------- Exit Option ----------
    if guess == "exit":
        print("Game exited. Secret word was:", secret)
        break

    # ---------- Empty Input ----------
    if guess == "":
        print("Please enter a word!")
        continue

    # ---------- Non Alphabet Input ----------
    if not guess.isalpha():
        print("Only alphabets allowed!")
        continue

    attempts += 1

    # ---------- Correct Guess ----------
    if guess == secret:
        print(f"Congratulations! You guessed it in {attempts} attempts.")
        break

    # ---------- Hint Logic ----------
    hint = ""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"

    print("Hint:", hint)
    print("Attempts left:", max_attempts - attempts)
    print()


# ---------- Game Over ----------
if attempts == max_attempts and guess != secret:
    print("Game Over!")
    print("Correct word was:", secret)
