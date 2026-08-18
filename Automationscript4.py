import sys

def main():
    if(len(sys.argv) ==2):
        if(sys.argv[1] =="--h"):
            print("this automation script is used to tgravel the directory")
            print("for better usage please check --u flag")

        elif(sys.argv[1] =="--u"):
            print("please execute the script as ")
            print("python filename.py directoryname")
            print("directory name should be absolute path")


        else:
            directoryname = sys.argv[1]
            print("directory name is :",directoryname)
    else:
        print('Invalid number of argument')
        print("please use --h or --u for more information")

    
if __name__ =="__main__":
    main()