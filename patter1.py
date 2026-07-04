def print1():
    for i in range(4):
        for j in range(4):
            print("*", end="")  # end="" keeps stars on the same line
        print()  # newline after each row

def main():
    print1()

if __name__ == "__main__":
    main()
