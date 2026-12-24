def sumNatural(num):
    sum = 0
    if (num < 0):
        print("Enter positive number")
    else:
        while (num > 0):
            sum = sum + num
            num = num - 1
    print("Sum of first N natural number is:", sum)

def main():
    no = int(input("Enter number:"))
    sumNatural(no)

if __name__ == "__main__":
    main()


