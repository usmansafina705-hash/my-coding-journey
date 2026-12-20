import random

Snake = 1
Water = -1
Gun = 0

choices = {
    "s": 1,
    "w": -1,
    "g": 0
}

names = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
}

while True:

    user_input = input("Choose Snake(s), Water(w), Gun(g): ").lower()

    if user_input not in choices:
        print("Invalid Choice! Please enter s, w or g.")
        continue

    user = choices[user_input]
    computer = random.choice([1, -1, 0])

    print(f"\nYou chose: {names[user]}")
    print(f"Computer chose: {names[computer]}")

    if user == computer:
        print("Draw!")

    elif (user == 1 and computer == -1) or \
         (user == -1 and computer == 0) or \
         (user == 0 and computer == 1):
        print("🎉 You Win!")

    else:
        print("😢 Computer Wins!")

    again = input("\nPlay Again? (y/n): ").lower()

    if again != "y":
        print("Thanks for playing!")
        break