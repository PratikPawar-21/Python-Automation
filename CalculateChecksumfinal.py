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

def main():
    Ret = CalculateChecksum("Demo.txt")

    print("checksum of file is :",Ret)


if __name__ =="__main__":
    main()