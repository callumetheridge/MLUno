import random
from Card import *
from CardType import *

class PlayStyles:
    DANGER_CARD_COUNT = 2
    WILD_TYPES = [CardType.WILD, CardType.WILD_DRAW_FOUR]
    
    @staticmethod
    def random_choice(playable_hand: list[Card], _) -> Card:
        return random.choice(playable_hand)
    
    @staticmethod
    def targeted_special_cards(playable_hand: list[Card], next_hand_size: int) -> Card:
        if next_hand_size <= PlayStyles.DANGER_CARD_COUNT:
            for card_type in [CardType.DRAW_TWO, CardType.SKIP, CardType.WILD_DRAW_FOUR]:
                attacks = [card for card in playable_hand if card.get_type() == card_type]
                if attacks:
                    return random.choice(attacks)

        return PlayStyles.wild_saver(playable_hand, next_hand_size)
    
    @staticmethod
    def wild_saver(playable_hand: list[Card], _) -> Card:
        non_wilds = [card for card in playable_hand if card.get_type() not in PlayStyles.WILD_TYPES]
        
        if len(non_wilds) == 0:
            return random.choice(playable_hand)
        
        return random.choice(non_wilds)
    
    @staticmethod
    def reinforcement_learning(playable_hand: list[Card], next_hand_size: int) -> Card:
        pass