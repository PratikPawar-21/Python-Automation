def main():
    try:
        fobj =open("demo.txt","r")
        print("file get open")

        fobj.seek(10,0)

        data = fobj.read()

        print(data)

    except FileNotFoundError as fobj:
        print("file is not present in directory")

if __name__ == "__main__":
    main()