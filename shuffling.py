#This is the main file for the shuffling code



def inshuffle(set_input, num_cards):# returns an output list which is reordered
    deck=[]
    for i in range(1, num_cards+1):
        deck.append(i)
    #print(deck)

    top=[]
    bottom=[]
    for i in range(1, (int(num_cards))/2+1):
        top.append(deck[i])
        bottom.append(deck[(int(num_cards))/2+i-1])

    print(top)
    print(bottom)


inshuffle([], 10)


