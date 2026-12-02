
import random

guess = input("Guess heads or tails: ").lower()

toss = random.choice(["heads", "tails"])

result = toss

print("Your Guess:", guess)
print("Coin Toss:", toss)
print("Result:", result)

if result == guess:
    print("Congratulations! You won.")
else:
    print("Sorry! You lost.")
