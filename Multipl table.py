number = int(input("Enter a number: "))

print(f"\nMultiplication Table for {number}\n")

for i in range(1, 21):
    print(f"{number} * {i} = {number * i}")
