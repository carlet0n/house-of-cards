import random
from typing import List, Optional
from card import Card
from deck import Deck


class Shoe:
    def __init__(self, num_decks: int = 6):
        self.num_decks = num_decks
        self.cards: List[Card] = []
        self._create_shoe()
    
    def _create_shoe(self) -> None:
        self.cards = []
        for _ in range(self.num_decks):
            deck = Deck()
            self.cards.extend(deck.cards)
    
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
    
    def needs_shuffle(self, penetration_threshold: float = 0.25) -> bool:
        total_cards = self.num_decks * 52
        remaining_ratio = len(self.cards) / total_cards
        return remaining_ratio <= penetration_threshold
    
    def reset_and_shuffle(self) -> None:
        self._create_shoe()
        self.shuffle()