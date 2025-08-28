from typing import List
from card import Card
from player import Player


class Dealer(Player):
    def __init__(self):
        super().__init__(name="Dealer", chips=0)
        self.hidden_card = None
    
    def should_hit(self) -> bool:
        hand_value = self.get_hand_value()
        
        if hand_value < 17:
            return True
        elif hand_value == 17:
            return self._has_soft_17()
        else:
            return False
    
    def _has_soft_17(self) -> bool:
        value = 0
        has_ace_as_11 = False
        
        for card in self.hand:
            if card.is_ace():
                if value + 11 <= 21:
                    value += 11
                    has_ace_as_11 = True
                else:
                    value += 1
            else:
                value += card.get_blackjack_value()
        
        return value == 17 and has_ace_as_11
    
    def get_visible_value(self) -> int:
        if len(self.hand) == 0:
            return 0
        
        visible_cards = self.hand[:-1] if len(self.hand) > 1 else self.hand
        value = 0
        aces = 0
        
        for card in visible_cards:
            if card.is_ace():
                aces += 1
                value += 11
            else:
                value += card.get_blackjack_value()
        
        while value > 21 and aces > 0:
            value -= 10
            aces -= 1
        
        return value
    
    def get_visible_hand(self) -> List[Card]:
        if len(self.hand) <= 1:
            return self.hand
        return self.hand[:-1]
    
    def reveal_hidden_card(self) -> None:
        pass