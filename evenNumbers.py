def evenNums(num):
    if num < 0:
        print("Please enter number greater than 0")
    else:
        for i in range(1,num+1):
            if (i % 2  == 0):
                print(i)

def main():
    no = int(input("Enter number:"))
    evenNums(no)

if __name__ == "__main__":
    main()