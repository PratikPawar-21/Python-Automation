def main():
    try:
        fobj =open("demo.txt","r")
        print("file get open")

        data = fobj.read(10)
        print(data)

        fobj.close()

    except FileNotFoundError as fobj:
        print("file is not present in directory")

if __name__ == "__main__":
    main()