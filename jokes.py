import random

print("😂 Welcome to Random Joke Generator 😂")

jokes = [
    "Why don’t programmers like nature? Because it has too many bugs.",
    "Why did the computer go to the doctor? Because it caught a virus!",
    "Why do Python programmers prefer dark mode? Because light attracts bugs!",
    "Why was the math book sad? Because it had too many problems.",
    "Why did the developer go broke? Because he used up all his cache.",
    "Why did the computer cross the road? To get to the other site.",
    "Why was the computer cold? Because it left its Windows open.",
    "Why did the smartphone need glasses? It lost its contacts.",
    "Why did the keyboard go to therapy? It had too many issues.",
    "Why did the monitor go to school? To improve its resolution.",

    "Why did the computer eat dinner? Because it was hungry for bytes.",
    "Why did the laptop go to the beach? To surf the web.",
    "Why did the bug get promoted? Because it was outstanding in its field.",
    "Why did the coder bring a ladder? To reach the high level.",
    "Why did the computer blush? Because it saw the user.",
    "Why did the RAM feel stressed? Too many tasks.",
    "Why did the website feel lonely? No visitors.",
    "Why did the CPU feel hot? Too much processing.",
    "Why did the database break up? Too many relationships.",
    "Why did the computer take a nap? It needed to reboot."
]

while True:
    input("\nPress Enter to get a joke...")

    print("\n🤣", random.choice(jokes))

    choice = input("\nDo you want another joke? (yes/no): ").lower()
    if choice != "yes":
        print("\nThanks for using Random Joke Generator! 😄")
        break
