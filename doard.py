import random

HEADS = "heads"
TAILS = "tails"
game = [HEADS,TAILS]


def rez_game(game) -> bool :
    my_vbr = "tails"
    rez = random.choice(game) == my_vbr
    return rez


def martingaile (balance, min_st,max_st):
    max = 0
    stavka = min_st
    lose_xod = 0
    while balance!=0:
        balance -= stavka
        lose_xod+=1
        if rez_game(game) == True:
            balance += stavka*2
            if balance > max:
                max = balance 
            
            stavka = min_st
        else:
            
            if stavka*2 > max_st and balance >= max_st:
                stavka = max_st
            else:
                if stavka*2 > balance:
                    stavka = balance
                else:
                    stavka *= 2
    bal_max = [max]
    return lose_xod,bal_max
def martingaile_n_player(n):
    game_n = [martingaile(5000,100,5000) for i in range(n)]
    return float(sum(game_n)/n), max(game_n) , min(game_n)



print (martingaile(100000,5000,1000000))
#PyQT6
#tkinter




    