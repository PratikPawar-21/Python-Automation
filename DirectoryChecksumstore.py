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

    Unique = 0
    Same = 0

    for foldername,subfolder,filename in os.walk(directoryname):
        for fname in filename:
            fname = os.path.join(foldername,fname)

            Checksum = CalculateChecksum(fname)

            print(f"{fname} : {Checksum}")

            if Checksum in duplicate:
                Same = Same + 1
                duplicate[Checksum].append(fname)
            else:
                Unique = Unique + 1
                duplicate[Checksum] = [fname]


    print("Unique file found :",Unique)
    print("duplicate file found :",Same)


def main():
    findduplicate("Test")

if __name__ =="__main__":
    main()