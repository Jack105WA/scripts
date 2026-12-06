import random

print("welcome to jacks casino")

option = int
pool = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]
money = 5000
drunk = 0
win = 0
faith = 100
while True:
    option = int(input("1 = Slot machine 2 = buy drink "))
    if option == 1 and money >=200:
        win = random.choice(pool)
        print(win)
        print("you did not win ):")
        money = money - 200
        print(f"money: ",money)
        faith = faith - 10
        print(f"Faith: ",faith)
    if win == 1:
        print("you get the money yay")
        money = money + 1000
        print(f"money: ",money)
        faith = 100
        print(f"Faith: ",faith)
    if option == 2:
        money = money - 50
        drunk = drunk + random.choice(pool)
        print(f"drunk: ",drunk)
        print(f"money: ",money)
        faith = faith + 10
        print(f"Faith: ",faith)
    if drunk > 100:
        print("you DIED")
        break
    if faith == 0:
        print("You left")
        break
input()