def multiTable(num):
    for i in range(1,11,1):
        res = num * i
        print(res)

def main():
    no = int(input("Enter number:"))
    multiTable(no)

if __name__ == "__main__":
    main()