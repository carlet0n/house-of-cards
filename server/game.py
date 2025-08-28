from typing import Dict, Any, Optional
from enum import Enum
from shoe import Shoe
from player import Player
from dealer import Dealer
from card import Card


class GamePhase(Enum):
    BETTING = "betting"
    DEALING = "dealing"
    PLAYING = "playing"
    DEALER_PLAYING = "dealer_playing"
    FINISHED = "finished"


class GameResult(Enum):
    PLAYER_WIN = "player_win"
    DEALER_WIN = "dealer_win"
    PUSH = "push"
    PLAYER_BLACKJACK = "player_blackjack"
    PLAYER_BUST = "player_bust"
    DEALER_BUST = "dealer_bust"


class BlackjackGame:
    def __init__(self):
        self.shoe = Shoe(6)
        self.shoe.shuffle()
        self.player = Player("Player", 1000)
        self.dealer = Dealer()
        self.phase = GamePhase.BETTING
        self.result: Optional[GameResult] = None
        self.message = "Place your bet to start!"
    
    def place_bet(self, amount: int) -> Dict[str, Any]:
        if self.phase != GamePhase.BETTING:
            return {"success": False, "error": "Can only bet during betting phase"}
        
        if not self.player.place_bet(amount):
            return {"success": False, "error": "Insufficient chips or invalid bet amount"}
        
        return {"success": True, "message": "Bet placed successfully"}
    
    def deal_initial_cards(self) -> Dict[str, Any]:
        if self.phase != GamePhase.BETTING or self.player.current_bet == 0:
            return {"success": False, "error": "Must place bet first"}
        
        self.phase = GamePhase.DEALING
        
        self.player.add_card(self.shoe.deal_card())
        self.dealer.add_card(self.shoe.deal_card())
        self.player.add_card(self.shoe.deal_card())
        self.dealer.add_card(self.shoe.deal_card())
        
        if self.player.is_blackjack:
            if self.dealer.is_blackjack:
                self.result = GameResult.PUSH
                self.message = "Both have blackjack! Push."
                self.player.push_bet()
            else:
                self.result = GameResult.PLAYER_BLACKJACK
                self.message = "Blackjack! You win!"
                self.player.win_bet(1.5)
            self.phase = GamePhase.FINISHED
        elif self.dealer.is_blackjack:
            self.result = GameResult.DEALER_WIN
            self.message = "Dealer has blackjack. You lose."
            self.phase = GamePhase.FINISHED
        else:
            self.phase = GamePhase.PLAYING
            self.message = "Hit or Stand?"
        
        return {"success": True, "message": "Cards dealt"}
    
    def hit(self) -> Dict[str, Any]:
        if self.phase != GamePhase.PLAYING:
            return {"success": False, "error": "Cannot hit during this phase"}
        
        card = self.shoe.deal_card()
        if not card:
            return {"success": False, "error": "No more cards in shoe"}
        
        self.player.hit(card)
        
        if self.player.is_bust:
            self.result = GameResult.PLAYER_BUST
            self.message = "Bust! You lose."
            self.phase = GamePhase.FINISHED
        elif self.player.get_hand_value() == 21:
            return self.stand()
        else:
            self.message = "Hit or Stand?"
        
        return {"success": True, "message": "Card dealt"}
    
    def stand(self) -> Dict[str, Any]:
        if self.phase != GamePhase.PLAYING:
            return {"success": False, "error": "Cannot stand during this phase"}
        
        self.player.stand()
        self.phase = GamePhase.DEALER_PLAYING
        
        while self.dealer.should_hit():
            card = self.shoe.deal_card()
            if not card:
                break
            self.dealer.hit(card)
        
        self._determine_winner()
        self.phase = GamePhase.FINISHED
        
        return {"success": True, "message": "Dealer finished playing"}
    
    def double_down(self) -> Dict[str, Any]:
        if self.phase != GamePhase.PLAYING:
            return {"success": False, "error": "Cannot double down during this phase"}
        
        if not self.player.can_double_down():
            return {"success": False, "error": "Cannot double down"}
        
        card = self.shoe.deal_card()
        if not card:
            return {"success": False, "error": "No more cards in shoe"}
        
        if self.player.double_down(card):
            if self.player.is_bust:
                self.result = GameResult.PLAYER_BUST
                self.message = "Bust! You lose."
                self.phase = GamePhase.FINISHED
            else:
                return self.stand()
            
            return {"success": True, "message": "Doubled down"}
        
        return {"success": False, "error": "Could not double down"}
    
    def _determine_winner(self):
        player_value = self.player.get_hand_value()
        dealer_value = self.dealer.get_hand_value()
        
        if self.dealer.is_bust:
            self.result = GameResult.DEALER_BUST
            self.message = "Dealer busts! You win!"
            multiplier = 2.0 if self.player.current_bet * 2 == self.player.current_bet else 1.0
            self.player.win_bet(multiplier)
        elif player_value > dealer_value:
            self.result = GameResult.PLAYER_WIN
            self.message = "You win!"
            self.player.win_bet(1.0)
        elif dealer_value > player_value:
            self.result = GameResult.DEALER_WIN
            self.message = "Dealer wins."
        else:
            self.result = GameResult.PUSH
            self.message = "Push!"
            self.player.push_bet()
    
    def new_game(self) -> Dict[str, Any]:
        if self.shoe.needs_shuffle():
            self.shoe.reset_and_shuffle()
        
        self.player.reset_hand()
        self.dealer.reset_hand()
        self.phase = GamePhase.BETTING
        self.result = None
        self.message = "Place your bet to start!"
        
        return {"success": True, "message": "New game started"}
    
    def get_game_state(self) -> Dict[str, Any]:
        return {
            "phase": self.phase.value,
            "message": self.message,
            "result": self.result.value if self.result else None,
            "player": {
                "name": self.player.name,
                "chips": self.player.chips,
                "current_bet": self.player.current_bet,
                "hand": [{"suit": card.suit.value, "rank": card.rank.value} for card in self.player.hand],
                "hand_value": self.player.get_hand_value(),
                "is_bust": self.player.is_bust,
                "is_blackjack": self.player.is_blackjack,
                "is_standing": self.player.is_standing
            },
            "dealer": {
                "name": self.dealer.name,
                "hand": [{"suit": card.suit.value, "rank": card.rank.value} for card in 
                        (self.dealer.hand if self.phase in [GamePhase.DEALER_PLAYING, GamePhase.FINISHED] 
                         else self.dealer.get_visible_hand())],
                "hand_value": (self.dealer.get_hand_value() if self.phase in [GamePhase.DEALER_PLAYING, GamePhase.FINISHED] 
                              else self.dealer.get_visible_value()),
                "is_bust": self.dealer.is_bust,
                "is_blackjack": self.dealer.is_blackjack
            },
            "shoe": {
                "cards_remaining": self.shoe.cards_remaining(),
                "needs_shuffle": self.shoe.needs_shuffle()
            }
        }