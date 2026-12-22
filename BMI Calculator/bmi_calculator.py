def read_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Please enter a number.")
            continue
        if value <= 0:
            print("Please enter a value greater than zero.")
            continue
        return value


height = read_positive_number("Enter your height in centimeters (cms) ")

weight = read_positive_number("Enter your weight in kg ")

height = height / 100

BMI = weight / (height ** 2)

print(f"Your Body Mass Index is {BMI:.2f}")

if BMI <= 16:
    print("You are severely underweight")

elif BMI <= 18.5:
    print("You are underweight")

elif BMI <= 25:
    print("You are Healthy")

elif BMI <= 30:
    print("You are overweight")

else:
    print("You are severely overweight")
