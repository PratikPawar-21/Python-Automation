import sys
import os
import hashlib

def CalculateChecksum(filename):
    fobj = open(filename,"rb")

    hobj = hashlib.md5()
    
    buffer = fobj.read(1024)

    while(len(buffer)>0):
        hobj.update(buffer)
        buffer = fobj.read(1024)

    fobj.close()
    return hobj.hexdigest()

def findduplicate(directoryname):

    Ret = False
    Ret = os.path.exists(directoryname)

    if Ret == False:
        print("path is invalid")
        return 

    Ret = os.path.isdir(directoryname)

    if Ret == False:
        print("it is not a directory")
        return

    duplicate = {}

    for foldername,subfolder,filename in os.walk(directoryname):
        for fname in filename:
            fname = os.path.join(foldername,fname)

            Checksum = CalculateChecksum(fname)

            if Checksum in duplicate:
                duplicate[Checksum].append(fname)

            else: 
                duplicate[Checksum] = [fname]

    return duplicate

def deleteduplicate(directoryname):
    MyDict = findduplicate(directoryname)


    Result = list(filter(lambda X : len(X) > 1, MyDict.values()))
    count = 0
    totaldeleted = 0

    for value in Result:
        for subvalue in value:
            count = count + 1
            if(count > 1):
                os.remove(subvalue)
                print("duplicate found :",subvalue)
                totaldeleted = totaldeleted + 1
        count = 0
            
    print("Total deleted file :",totaldeleted)
def main():
    data = deleteduplicate("Test")
    

if __name__ =="__main__":
    main()