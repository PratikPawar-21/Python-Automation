import os

def main():

    if(os.path.exists("demo.txt")):
        print("file is present in current directory")
    else:
        print("there is no such directory")
   
if __name__ == "__main__":
    main()