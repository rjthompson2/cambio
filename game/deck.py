import random

class Card():
    def __init__(self, suit, rank, points):
        self.suit = suit
        self.rank = rank
        self.points = points

    def __repr__(self):
        if self.rank != "Joker":
            return self.rank+" of "+self.suit+": "+str(self.points)
        return self.suit+" "+self.rank+": "+str(self.points)

class Deck():
    deck = []

    def calculate_points(self, suit, rank):
        if rank.isdigit():
            return int(rank)
        elif rank == "Ace":
            return 1
        elif suit not in ['Hearts', 'Diamonds'] or rank != "King":
            return 10
        else:
            return -1

    def shuffle(self):
        suits = ['Spades', 'Clubs', 'Hearts', 'Diamonds']
        ranks = [
            "Ace",
            "King",
            "Queen",
            "Jack",
            "10",
            "9",
            "8",
            "7",
            "6",
            "5",
            "4",
            "3",
            "2"
        ]

        points = [

        ]

        for suit in suits:
            for rank in ranks:
                self.deck.append(Card(suit, rank, self.calculate_points(suit, rank)))
            
        self.deck.append(Card("Red", "Joker", 0))
        self.deck.append(Card("Black", "Joker", 0))

    def draw(self):
        return self.deck.pop(random.randint(0, len(self.deck)))