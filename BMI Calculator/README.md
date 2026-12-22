# BMI Calculator ⚖️

**Body Mass Index (BMI)** is a measure of body weight relative to height. It is commonly used as a quick, inexpensive screening tool to classify people as underweight, healthy or overweight. This script calculates your BMI and tells you which category it falls into.

## 📌 What you'll learn
- Reading numbers with `float(input())` and validating them
- Arithmetic with the `**` (power) operator
- `if` / `elif` / `else` chains
- Formatting numbers with f-strings (`{BMI:.2f}`)

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "BMI Calculator"
python bmi_calculator.py
```

## 📌 Example
```
Enter your height in centimeters (cms) 170
Enter your weight in kg 67
Your Body Mass Index is 23.18
You are Healthy
```

## 📌 How it works
BMI = weight (kg) ÷ height (m)². The height is entered in centimetres, so it is divided by 100 first.

| BMI | Result |
|---|---|
| 16 or less | Severely underweight |
| up to 18.5 | Underweight |
| up to 25 | Healthy |
| up to 30 | Overweight |
| above 30 | Severely overweight |

> BMI is only a rough guide and doesn't account for muscle mass, age or body shape.

## 📌 Ideas to extend
- Support feet/inches and pounds
- Show the healthy weight range for the entered height
