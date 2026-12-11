This is the repository for PROMYS Exploration lab, shuffling cards. The program is meant to calculate the in shuffle and out shuffle period with different deck sizes and print the output as a list. The program does this by defining an in shuffle and an out shuffle formula for a certain number of cards, outputting the positions of every card after the shuffle. 


shuffling.py: Simulates perfect card shuffles and tracks card positions.

period_cards.py: Calculates shuffle periods for different deck sizes.

n_shuffle.py: Explores shuffling with multiple piles.

For a deck containing N cards, where N is even:

In-shuffle:
I(c)=(2c+1)\bmod(N+1) 
Out-shuffle:
O(c)=2c\bmod(N-1) 
For the out-shuffle, the last card remains fixed.
