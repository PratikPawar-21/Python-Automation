import os

def main():
    for FolderName,subfolder,filename in os.walk("marvellous"):
        print("folder name :",FolderName)

        for subf in subfolder:
            print("subfolder name :",subf)

        for fname in filename:
            print("file name :",fname)

if __name__ =="__main__":
    main()