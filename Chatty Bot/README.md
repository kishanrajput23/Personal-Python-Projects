# Chatty Bot ☕

A friendly rule-based chatbot that works as a café barista. It takes your coffee order step by step (size, drink, milk for lattes, and cup type) and then asks for your name.

## 📌 What you'll learn
- Splitting a program into small functions
- Menus with `input()` and `if` / `elif` / `else`
- Handling invalid answers by asking again (using recursion)
- Formatting strings with `.format()`

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Chatty Bot"
python "chatty bot.py"
```

## 📌 Example
```
Welcome to the cafe!
What size drink can I get for you?
[a] Small
[b] Medium
[c] Large
> b
What type of drink would you like?
[a] Brewed Coffee
[b] Mocha
[c] Latte
> c
And what kind of milk for your latte?
...
> e
Alright, that's a medium oat latte.
Do you want a mug for here, a cup to-go, or a refill of your own cup?
...
> a
Awesome! Your order will be ready in a mug soon!
Can I get your name please? Kishan
Thanks, Kishan! Your drink will be ready shortly.
```

## 📌 How it works
- Each question is its own function (`get_size`, `get_drink_type`, `order_latte`, `extra_options`) that returns the customer's choice.
- If you type an answer that isn't on the menu, `print_message()` explains the problem and the function calls itself again to repeat the question.
- `coffee_bot()` puts all the steps together.

## 📌 Ideas to extend
- Add prices and print a bill at the end
- Let the customer order more than one drink
- Add more drinks such as tea or hot chocolate
