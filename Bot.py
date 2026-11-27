from Card import *
from BotType import *
from PlayStyles import *

class Bot:
    def __init__(self, type: BotType):
        self.type = type
    
    def get_next_card(self, previous_card: Card, playable_hand: list[Card], next_hand_size: int) -> Card:
        methods = {
            BotType.RANDOM: PlayStyles.random_choice,
            BotType.TARGETED_SPECIAL_CARDS: PlayStyles.targeted_special_cards,
            BotType.WILD_SAVER: PlayStyles.wild_saver,
            BotType.REINFORCEMENT_LEARNING: PlayStyles.reinforcement_learning
        }
        
        method = methods.get(self.type)
        return method(previous_card, playable_hand, next_hand_size)