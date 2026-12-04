import random

print("dice streak")
diceart = """
    ---------------
    |              |
    |              |
    |      *       |
    |              |
    |              |
    ----------------"""
print(diceart)

streak: int = 0
lastroll: int = 0
nums: int = [1,2,3,4,5,6]
rolled: int = random.choice(nums)
dostreak: int = 0

def set_last():
    dostreak: int + 1
    if dostreak == 2:
        dostreak: int = 0
        lastroll = rolled
    if lastroll == rolled:
        streak + 1
        print(streak)

print(rolled)
set_last()
