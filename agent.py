import random

ANSWERS = ["Yes.", "No.", "Maybe.", "Have you tried turning it off and on again?", "42."]

while True:
    q = input("you> ")
    if q.strip().lower() in ("quit", "exit"):
        break
    print("agent>", random.choice(ANSWERS))
