numbers = [12, 7, 18, 5, 9, 20, 30]

even = 0
odd = 0

for i in numbers:
    if i % 2 == 0:
        print(i, "Even")
        even += 1
    else:
        print(i, "Odd")
        odd += 1

print("Total Even Numbers:", even)
print("Total Odd Numbers:", odd)