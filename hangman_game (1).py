# Hangman Game
# Python project

import random

name = input("What is your name? ")
print("Good luck!", name)

words = [
    'rainbow', 'computer', 'science', 'programming', 'python',
    'mathematics', 'player', 'condition', 'reverse', 'water',
    'board', 'geeks', 'sparrow', 'table', 'book', 'panda',
    'jupyter', 'chair', 'keyboard', 'pencil'
]

word = random.choice(words)
s1 = '*' * len(word)
print("Guess the characters of - ", s1)

turn = int(input("Enter no of times you want to try: "))
t = turn
fail = 0
success = 0
s = ''

while turn > 0 and success < len(word):
    print("The word remains - ", s1)
    w = input("Enter a character: ")

    if w == word[success]:
        print(w)
        success += 1
        print("Good guess")
        turn -= 1
        s = s + w
        s1 = s + '*' * (len(word) - success)
    else:
        print("Wrong choice, try more")
        turn -= 1
        print("You have", turn, "more guesses")
        fail += 1

if turn == 0:
    print("You Loose")
else:
    print("You won!")
    print("Your score is -", (t - fail) / t * 100)
