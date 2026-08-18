def main():
    try:
        fobj =open("demo.txt","w")
        print("file get open")

        fobj.close()
    except FileNotFoundError as fobj:
        print("file is not present in directory")

if __name__ == "__main__":
    main()