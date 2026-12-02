from game_helper.utils import create_deck,shuffle,hand_deck,user_replace,computer_hand,get_winner,update_score,totai_winner,end_game,return_cards
from game_helper.ui import show_hand,user_pick,show_replaced_cards,winner_printer,score_printer

def poker():
    count = 0
    c_wins = 0
    u_wins = 0
    flag = True
    while count < 10 and flag:
        deck = create_deck()
        shuffle(deck)
        u_hand = hand_deck(deck)
        show_hand("player",u_hand)
        pick = user_pick()
        u_changed = pick
        if pick:
            u_changed = len(pick)
            u_hand = user_replace(deck,u_hand,pick)
        computer_move= computer_hand(deck)
        c_hand =  computer_move[0]
        c_changed = computer_move[1]
        show_replaced_cards(u_changed,c_changed)
        show_hand("player",u_hand)
        show_hand("Computer",c_hand)
        winner = get_winner(c_hand,u_hand)
        winner_printer(winner)
        c_wins += update_score("Computer",winner)
        u_wins += update_score("player",winner)
        score_printer(c_wins,u_wins,winner)
        count += 1
        if end_game(c_wins,u_wins):
            flag = False
        print("----------------")
    totai_winner(u_wins,c_wins)
poker()


    



