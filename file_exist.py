import os

def main():
    ret = os.path.exists("demo.txt")

    if(ret==True):
        print("file is present in current directory")
    else:
        print("there is no such directory")
   
if __name__ == "__main__":
    main()