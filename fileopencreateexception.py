def main():
    try:
        open("demo.txt","w")
        print("file get open")

    except FileNotFoundError as fobj:
        print("file is not present in directory")

if __name__ == "__main__":
    main()