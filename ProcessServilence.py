#python processservilence.py 2 marvellouslog
#python processsurvilence.py

import psutil
import sys
import os
def main():

    Border = "-"*50
    print(Border)
    print("--------Marvellous platform survillence system---------")
    print(Border)

    if(len(sys.argv)==2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("this automation script is used to perform")
            print("1: it fetch the information of running process")
            print("2: it fetch the information about the primary storage as RAM")
            print("3: it fetch the information about the secondary storage as HDD")
            print("4: it fetch the information about the microprocessor")
            print("5 : it get auto schedule periodically")
            print("6: it maintain all the record into")
            
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("use the automation script as :")
            print(f"python {sys.argv[0]} time_intervall")
            


    elif(len(sys.argv)==3):
        if(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            pass

    else:
        print("Invallid number of arguments")
        print("unable to proceed as argument are not matching")
        print("please use --h or --u flag for getting more details")


    print(Border)
    print("Thank you for using our automation system")
    print(Border)

if __name__ == "__main__":
    main()