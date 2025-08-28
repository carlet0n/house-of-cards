import random
from typing import List, Optional
from card import Card, Suit, Rank


class Deck:
    def __init__(self):
        self.cards: List[Card] = []
        self._create_deck()
    
    def _create_deck(self) -> None:
        self.cards = []
        for suit in Suit:
            for rank in Rank:
                self.cards.append(Card(suit, rank))
    
    def shuffle(self) -> None:
        random.shuffle(self.cards)
    
    def deal_card(self) -> Optional[Card]:
        if self.cards:
            return self.cards.pop()
        return None
    
    def cards_remaining(self) -> int:
        return len(self.cards)
    
    def is_empty(self) -> bool:
        return len(self.cards) == 0
    
    def reset(self) -> None:
        self._create_deck()
        self.shuffle()