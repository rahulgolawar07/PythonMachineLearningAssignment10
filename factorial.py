def factorial(num):
    if num < 0:
        print("Enter number greater than 0")
    else:
        fact = 1
        for i in range(1, num + 1):
            fact = fact * i
        print("Factorial of number is:",fact)

def main():
    no = int(input("Enter number to find factorial:"))
    factorial(no)

if __name__ == "__main__":
    main()