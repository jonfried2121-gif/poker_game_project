from game_helper.rankings import full_house,two_of_two,two_of_a_kind



def sort_from_big_to_small(hand:list[tuple]):
    new_hand = sorted(hand, key = lambda k : k[0],reverse=True)
    return new_hand

def get_total(cards:list[tuple]):
    total = 0
    for card in cards:
        total += card[0]
    return total


def flush_winner(computer,player):
    sum_computer = get_total(computer)
    sum_player = get_total(player)
    if sum_computer > sum_player:
        return
    if sum_computer < sum_player:
        return True
        

def two_zoog_winner(computer:list[tuple],player:list[tuple]):
    computer = computer[:]
    player = player[:]
    if two_of_two(computer)  and two_of_two(player):
        computer_z = two_of_two(computer)
        player_z = two_of_two(player)
        for i in range(2):
            if computer_z[i] > player_z[i]:
                return
            if computer_z[i] < player_z[i]:
                return True
            computer.remove(computer_z[i])
            computer.remove(computer_z[i])
            player.remove(player_z[i])
            player.remove(player_z[i])
            continue
        return computer[0] < player[0]
    return

def zoog_winner(computer:list[tuple],player:list[tuple]):
    computer = computer[:]
    player = player[:]
    if two_of_a_kind(computer) and two_of_a_kind(player):
        computer_z = two_of_a_kind(computer)
        player_z = two_of_a_kind(player)
        if computer_z[0] > player_z[0]:
            return
        if computer_z[0] < player_z[0]:
            return True
        computer.remove(computer_z[0])
        computer.remove(computer_z[0])
        player.remove(player_z[0])
        player.remove(player_z[0])
        return bigger_card_winner(computer,player)
    else:
        return
    
    

def bigger_card_winner(computer,player):
    computer = sort_from_big_to_small(computer)
    player = sort_from_big_to_small(player)
    for i in range(len(computer)):
        if computer[i] > player[i]:
            return
        if computer[i] < player[i]:
            return True
     