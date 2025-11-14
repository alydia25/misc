import time
import datetime

def countdown(h, m, s):
    total = h * 3600 + m * 60 + s

    while total > 0:
        timer = datetime.timedelta(seconds = total)
        print(timer, end="\r")
        time.sleep(1)
        total -= 1
    print("Time's up!")

def five():
    return(0, 5, 0)

def twtyfive():
    return(0, 25, 0)

def pomodoro(cycles):
    while cycles > 0:
        countdown(*five()) # Break
        countdown(*twtyfive()) # Work
        cycles -= 1

# countdown(int(h), int(m), int(s))
cycles = input("Please input the number of Pomodoro cycles to complete: ")
pomodoro(int(cycles))
