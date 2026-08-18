import sys

def main():
    if(len(sys.argv) ==2):
        if(sys.argv[1] =="--h"):
            print("help")

        elif(sys.argv[1] =="--u"):
            print("usage")
            print("directory name is :",directoryname)
        else:
            directoryname = sys.argv[1]
            print("directory name is :",directoryname)
    else:
        print('Invalid number of argument')
        print("please use --h or --u for more information")

    
if __name__ =="__main__":
    main()