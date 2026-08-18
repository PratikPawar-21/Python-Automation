import os

def main():
    for FolderName,subfolder,filename in os.walk("marvellous"):
        print("folder name :",FolderName)

        for sub in subfolder:
            print("subfolder name :",subf)

if __name__ =="__main__":
    main()