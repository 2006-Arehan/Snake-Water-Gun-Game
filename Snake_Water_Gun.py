import random


snake = """
      /^\\/^\\
    _|__|  O|
   \\/     /~
    \\____|
"""

water = """
   ~~~~~~~~~~
     WATER
   ~~~~~~~~~~
"""

gun = """
      __________
     / ________|
    | |======
    |_|______
"""

items = {
    "s": ("Snake", "🐍", snake),
    "w": ("Water", "💧", water),
    "g": ("Gun", "🔫", gun)
}

computer = random.choice(["s", "w", "g"])

user = input("Enter 's' for Snake, 'w' for Water, or 'g' for Gun: ").lower()

if user not in items:
    print("\nInvalid Input! Please enter s, w, or g.")
else:
    print("\n" + "=" * 40)
    print("         SNAKE WATER GUN GAME")
    print("=" * 40)

    print("\nYour Choice:")
    print(f"{items[user][1]} {items[user][0]}")
    print(items[user][2])

    print("Computer's Choice:")
    print(f"{items[computer][1]} {items[computer][0]}")
    print(items[computer][2])

    if user == computer:
        result = "It's a Draw! 🤝"

    elif (user == "s" and computer == "w") or \
         (user == "w" and computer == "g") or \
         (user == "g" and computer == "s"):
        result = "Congratulations! You Win! 🎉"

    else:
        result = "Computer Wins! Better Luck Next Time. 😔"

    print("=" * 40)
    print("Result :", result)
    print("=" * 40)