def main():
    try:
        fobj =open("demo.txt","a")
        print("file get open")

        fobj.write(" pune maharashtra")

        fobj.close()
    except FileNotFoundError as fobj:
        print("file is not present in directory")

if __name__ == "__main__":
    main()