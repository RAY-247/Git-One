
name = input("Enter your Name")
maths = float(input("Maths marks: "))
science = float(input("Science marks: "))
english = float(input("English marks: "))

total = maths + science + english
percentage = total / 300 * 100
print(f"{name}, total: {total}, percentage: {percentage:.2f}%")