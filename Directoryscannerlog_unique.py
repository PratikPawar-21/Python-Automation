import sys
import os
import time

def directoryscanner(directoryPath):
    timestamp = time.ctime()
    logfilename = "marvellous%s.log"%(timestamp)
    logfilename = logfilename.replace(" ","_")
    logfilename = logfilename.replace(":","_")

    print("log file gets created with name :",logfilename)

    print("file name is :",logfilename)

    fobj = open("logfilename","w")

    fobj.write("marvellous automation script \n")

    fobj.write("file from the directory are \n")

    for FolderName,subfolder,FileName in os.walk(directoryPath):
        for Fname in FileName:
            fobj.write(Fname+"\n")

def main():
    Border = "-"*40
    print(Border)
    print("Marvellous automation script")
    print(Border)

    if(len(sys.argv) ==2):
        if(sys.argv[1] =="--h"):
            print("this automation script is used to tgravel the directory")
            print("for better usage please check --u flag")

        elif(sys.argv[1] =="--u"):
            print("please execute the script as ")
            print("python filename.py directoryname")
            print("directory name should be absolute path")


        else:
            directoryscanner(sys.argv[1])
            
    else:
        print('Invalid number of argument')
        print("please use --h or --u for more information")

    print(Border)
    print("Thanku for visiting Marvellous automation script")
    print(Border)

    
if __name__ =="__main__":
    main()