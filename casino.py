import random

print("welcome to jacks casino (ultra rigged)")

option = int(input("1 = Slot machine"))
pool = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]
money = 5000

while True:
    option = int(input("1 = Slot machine "))
    if option == 1 and money >=200:
        win = random.choice(pool)
        print(win)
        print("you did not win ):")
        money = money - 200
        print(f"money: ",money)
    if win == 1:
        print("you get the money yay")
        money = money + 1000
        print(f"money: ",money)
