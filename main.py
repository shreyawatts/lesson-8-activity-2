numerator = int(input("Enter a numerator:" ))
denominator = int(input("Enter a denominator:"))
if numerator % denominator == 0:
    print(numerator, "is dividable by", denominator)
else:
    print(numerator, "is not divisible by", denominator)