def main():
    try:
        open("demo.txt","r")
        print("file get open")

    except FileNotFoundError as fobj:
        print("file is not present in directory")

if __name__ == "__main__":
    main()