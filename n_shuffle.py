import numpy as np
import matplotlib.pyplot as plt

# first shuffle (e.g., cards are dealt in the same order the cards were split)
def n_shuffle(cards, n):
    new_cards = []
    
    for i in cards:
        splits = np.array_split(cards, n)
    chunk_len = len(splits[0])

    x=0
    while x < chunk_len:
        for chunk in splits:
            new_cards.append(int(chunk[x]))
        x+=1
    return new_cards

# period of the cards with n splits
def period(cards, n):
    original = cards.copy()
    shuffles = 0
    
    while True:
        cards = n_shuffle(cards, n) 
        shuffles += 1
        
        if cards == original:
            return shuffles


# testing for n-hand shuffles
period_length = []
n = 3
for i in range(n,101,n):
    cards = list(range(1,i+1))
    period_length.append(period(cards,n))
    #print(f"{len(cards)} cards: {period_length[-1]}")

plt.plot(range(n,101,n), period_length, marker='o')
plt.title(f'Period of Cards after {n}-Hand Out-Shuffling')
plt.xlabel('Cards')
plt.ylabel('Period (Shuffles)')
plt.show()
