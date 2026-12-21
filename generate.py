import random

coin =  random.choice(["heads" , "tails"])
number = random.randint(1 , 10)
print(coin)
print(number)

cards = ["jack" , "queen" , "king"]
random.shuffle(cards)
for card in cards:
    print(card)

import statistics
print(statistics.mean([100 , 90]))