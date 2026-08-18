import sys
import os
import time
import schedule

def directoryscanner(directoryPath = "marvellous"):
    Border = " "*50

    timestamp = time.ctime()
    logfilename = "marvellous%s.log"%(timestamp)
    logfilename = logfilename.replace(" ","_")
    logfilename = logfilename.replace(":","_")

    ret = False

    ret = os.path.exists(directoryPath)

    if(ret==False):
        print("marvellous automation error :There is no such directory with name",directoryPath)
        return

    ret = os.path.isdir(directoryPath)

    if(ret==False):
        print("marvellous automation error : IT is not a directory with name ",directoryPath)
        return


    print("log file gets created with name :",logfilename)


    fobj = open("logfilename","w")
    fobj.write(Border)

    fobj.write("marvellous automation script \n")

    fobj.write("file from the directory are \n")

    fobj.write(Border+"\n\n")

    totalfiles = 0
    emptyfiles = 0

    for FolderName,subfolder,FileName in os.walk(directoryPath):
        for Fname in FileName:
            totalfiles = totalfiles + 1

            Fname = os.path.join(FolderName,Fname)
            fobj.write(f"{Fname}:{os.path.getsize(Fname)}")


            if (os.path.getsize(Fname)) == 0:
                emptyfiles = emptyfiles + 1
                os.remove(fname)
    
    fobj.write(Border+"\n\n")
    fobj.write("total file scanned :"+totalfiles+"\n")
    fobj.write("total empty files found and delet :"+emptyfiles+"\n")

    fobj.write("log file get created at :"+timestamp)
    fobj.write("\n"+Border+"\n")


def main():
    Border = "-"*50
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
          # schedule.every(1).second.do(directoryscanner,sys.argv[1])

          # while True:
           # schedule.run_pending()
            #time.sleep(1)
            
    else:
        print('Invalid number of argument')
        print("please use --h or --u for more information")

    print(Border)
    print("Thanku for visiting Marvellous automation script")
    print(Border)

    
if __name__ =="__main__":
    main()