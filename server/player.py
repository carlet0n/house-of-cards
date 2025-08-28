from typing import List
from card import Card


class Player:
    def __init__(self, name: str = "Player", chips: int = 1000):
        self.name = name
        self.chips = chips
        self.hand: List[Card] = []
        self.current_bet = 0
        self.is_bust = False
        self.is_blackjack = False
        self.is_standing = False
    
    def place_bet(self, amount: int) -> bool:
        if amount <= self.chips and amount > 0:
            self.current_bet = amount
            self.chips -= amount
            return True
        return False
    
    def add_card(self, card: Card) -> None:
        self.hand.append(card)
        self._update_hand_status()
    
    def get_hand_value(self) -> int:
        value = 0
        aces = 0
        
        for card in self.hand:
            if card.is_ace():
                aces += 1
                value += 11
            else:
                value += card.get_blackjack_value()
        
        while value > 21 and aces > 0:
            value -= 10
            aces -= 1
        
        return value
    
    def _update_hand_status(self) -> None:
        hand_value = self.get_hand_value()
        
        if hand_value > 21:
            self.is_bust = True
        elif hand_value == 21 and len(self.hand) == 2:
            self.is_blackjack = True
    
    def hit(self, card: Card) -> None:
        self.add_card(card)
    
    def stand(self) -> None:
        self.is_standing = True
    
    def can_double_down(self) -> bool:
        return len(self.hand) == 2 and self.chips >= self.current_bet
    
    def double_down(self, card: Card) -> bool:
        if self.can_double_down():
            self.chips -= self.current_bet
            self.current_bet *= 2
            self.add_card(card)
            self.stand()
            return True
        return False
    
    def win_bet(self, multiplier: float = 1.0) -> None:
        winnings = int(self.current_bet * (1 + multiplier))
        self.chips += winnings
    
    def lose_bet(self) -> None:
        pass
    
    def push_bet(self) -> None:
        self.chips += self.current_bet
    
    def reset_hand(self) -> None:
        self.hand = []
        self.current_bet = 0
        self.is_bust = False
        self.is_blackjack = False
        self.is_standing = False
    
    def get_hand_display(self) -> str:
        return ", ".join([str(card) for card in self.hand])
    
    def __str__(self) -> str:
        return f"{self.name} - Chips: {self.chips}, Hand: {self.get_hand_display()}, Value: {self.get_hand_value()}"