import os

def main():
    for FolderName,subfolder,filename in os.walk("marvellous"):
        print(FolderName)

if __name__ =="__main__":
    main()