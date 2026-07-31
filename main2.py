# While loop
i = 1

while i <= 10:
    print(i)
    i += 1


i = 10

while i >= 1:
    print(i)
    i -= 1

i = 2

while i <= 20:
    print(i)
    i += 2

i = 1
total = 0

#Calculate the sum of first 10 numbers
while i <= 10:
    total += i
    i += 1

print("Sum =", total)