def in_shuffle(cards): # the bottom card of the top pile ends up on the bottom of the deck (e.g. the bottom card changes after every shuffle)
    for i in range(len(cards)):
        cards[i] = (2*cards[i]+1) % (len(cards)+1)
    return cards

def out_shuffle(cards): # the bottom card stays on the bottom card and the top card stays on the top
    for i in range(len(cards)):
        if i == len(cards) - 1:
            continue      
        cards[i] = (2 * cards[i]) % (len(cards)- 1)
    return cards

def outperiod_cards(cards): # solve for the period of outshuffling cards
    original = cards.copy()
    shuffles = 0
    
    while True:
        cards = out_shuffle(cards) 
        shuffles += 1
        
        if cards == original:
            return shuffles

def inperiod_cards(cards): # solve for the period of inshuffling cards
    original = cards.copy()
    shuffles = 0
    
    while True:
        cards = in_shuffle(cards) 
        shuffles += 1
        
        if cards == original:
            return shuffles
        
out_periods = [] # list of all outshuffling periods for decks of length n
in_periods = [] # list of all inshuffling periods for decks of length n
short_out = [] # list of deck lengths where outshuffling period < inshuffling period 
short_in = [] # list of all deck lengths where inshuffling period < outshuffling period

for n in range(2,53,2):
    deck = list(range(n))
    #print(f"{n} cards: \n Outshuffling Period: {outperiod_cards(deck)}\n Inshuffling Period: {inperiod_cards(deck)}") 
    out_periods.append(outperiod_cards(deck))
    in_periods.append(inperiod_cards(deck))

    if outperiod_cards(deck) > inperiod_cards(deck):
        short_in.append(n)
    else:
        short_out.append(n)


print(out_periods,"\n",in_periods)
print(short_out,"\n",short_in)
