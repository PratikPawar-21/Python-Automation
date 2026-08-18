import sys

def main():
    if(len(sys.argv) ==2):
        directoryname = sys.argv[1]
        print("directory name is :",directoryname)
    else:
        print('Invalid number of argument')

    
if __name__ =="__main__":
    main()