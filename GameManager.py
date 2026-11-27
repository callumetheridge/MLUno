from Card import *
from Dealer import *
from CardColour import *
from InOutHandler import *
from MoveHandler import *
from Bot import *

class GameManager:
    def __init__(self, player_count: int):
        deck_builder = DeckBuilder()
        self.dealer = Dealer(deck_builder, player_count)
        self.player_count = self.dealer.get_player_count()
    
    def increment_player_index(self, current_player_index: int) -> int:
        return (current_player_index + 1) % self.player_count
    
    def run_game(self) -> int:
        hands = self.dealer.get_hands()
        previous_card = self.dealer.get_first_card()
        next_card = None
        placed_cards = [previous_card]
        
        running = True
        pickup_on_previous_turn = False
        current_player_index = 0
        pickup_count = 0
        
        in_out_handler = InOutHandler()
        move_handler = MoveHandler(hands)
        players = [Bot(BotType.RANDOM), Bot(BotType.RANDOM), Bot(BotType.RANDOM), Bot(BotType.RANDOM)]
        
        while running:
            previous_card = placed_cards[-1]
            pickup_count += move_handler.get_additional_pickup_amount(previous_card, pickup_on_previous_turn)
            has_valid_card = MoveHandler.has_valid_card(previous_card, hands[current_player_index], pickup_count != 0)
            
            if not has_valid_card:
                updated_pickup_count = pickup_count if pickup_count != 0 else 1
                self.dealer.handle_deck_refill(updated_pickup_count, placed_cards)
                self.dealer.pickup_cards(updated_pickup_count, current_player_index)
                in_out_handler.show_pickup(hands[current_player_index], updated_pickup_count, current_player_index + 1)
                play_from_pickup = False
                has_valid_card = MoveHandler.has_valid_card(previous_card, hands[current_player_index], pickup_count != 0)
                
                if updated_pickup_count == 1 and has_valid_card:
                    play_from_pickup = in_out_handler.play_from_pickup(hands[current_player_index][-1])
                
                if pickup_count != 0:
                    pickup_on_previous_turn = True
                    pickup_count = 0
                    
                next_card = hands[current_player_index][-1]
                hands[current_player_index].remove(next_card)
                current_player_index = self.increment_player_index(current_player_index)
                
                if not play_from_pickup:
                    in_out_handler.end_turn()
                    continue
            
            else:
                next_card = players[current_player_index].get_next_card(previous_card, hands[current_player_index])
                hands[current_player_index].remove(next_card)
            
            if len(hands[current_player_index]) == 0:
                return current_player_index + 1
            
            placed_cards.append(next_card)
            pickup_on_previous_turn = False
            current_player_index, colour_pick_needed = move_handler.handle_move(current_player_index, next_card)
            
            if colour_pick_needed:
                next_card.set_colour(in_out_handler.get_colour_choice())
                
            in_out_handler.end_turn()
            
        return -1