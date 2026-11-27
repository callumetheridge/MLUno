from enum import Enum

class BotType(Enum):
    RANDOM_CHOICE = 0,
    PLAY_DRAW_CARDS_EARLY = 1,
    TARGETED_SPECIAL_CARDS = 2,
    WILD_SAVER = 3,
    REINFORCEMENT_LEARNING = 4