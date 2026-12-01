# A program which calculates all of the prime factors of a number

# count is the number to find the prime factors of
count = int(input("Type in a whole number: "))
while count < 1:
    count = int(input("Please type in a whole number of 1 or more: "))

# An option to not use the user input option
#count = 100000000

prime_factors = []
remaining = count

# Cacluates all prime factors by dividing by each number in turn until the \
# number reaches the square root of the remaining number
# Integer division (//) is used so that large numbers stay exact
n = 2
while n * n <= remaining:
    while remaining % n == 0:
        remaining = remaining // n
        prime_factors.append(n)
    n += 1
# Whatever is left over (if more than 1) is the last prime factor
if remaining > 1:
    prime_factors.append(remaining)
if prime_factors == []:
    prime_factors = [count]

print("The prime factors of " + str(count) + " are:")
print(prime_factors)
