def main():
   
    N = int(input("Enter N: "))

    numbers = []

    for i in range(N):
        num = int(input(f"Enter number {i + 1}: "))
        numbers.append(num)

   
    X = int(input("Enter X: "))

  
    if X in numbers:
        print(numbers.index(X) + 1)  # 1-based index
    else:
        print(-1)


if __name__ == "__main__":
    main()