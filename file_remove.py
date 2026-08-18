import os

def main():
    try:
        os.remove("demo.txt")  

    except FileNotFoundError as fobj:
        print("file is not present in directory")

if __name__ == "__main__":
    main()