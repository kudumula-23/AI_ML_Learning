numbers = [15, 30, 8, 45, 20, 10]

largest = numbers[0]

for i in numbers:
    print(i)

    if i > largest:
        largest = i

print("Largest Number:", largest)