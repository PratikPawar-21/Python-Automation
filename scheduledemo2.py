import schedule
import time
import datetime

def display():
    print("jay Ganesh.....",datetime.datetime.now())

def main():
    print("Automation script started")

    schedule.every(1).minute.do(display)
    #issue



if __name__ == "__main__":
    main()