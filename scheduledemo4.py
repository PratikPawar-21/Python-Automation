import schedule
import time
import datetime

def display():
    print("jay Ganesh.....",datetime.datetime.now())

def main():
    print("Automation script started")

    schedule.every(1).seconds.do(display)
    
    while True:
        schedule.run_pending()
        time.sleep(1)

    print("end of automation script")



if __name__ == "__main__":
    main()