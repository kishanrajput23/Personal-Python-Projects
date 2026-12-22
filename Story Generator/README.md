# Story Generator 📖

The `random` module can do more than pick numbers. This script creates a new short story every time you run it, by randomly choosing each part of the sentence from a list.

## 📌 What you'll learn
- Storing related words in lists
- Picking random items with `random.choice()`
- Joining strings together

## 📌 Requirements
- Python 3.10+ (standard library only)

## 📌 How to run
```bash
cd "Story Generator"
python Story_Generator.py
```

## 📌 Example
```
Yesterday, a cat named Ali that lived in Germany, went to the cinema and solved a mystery.
```
Run it again and you'll get a different story.

## 📌 How it works
The story has six parts: **when** it happened, **who**, their **name**, where they **lived**, where they **went**, and what **happened**. Each part has a list of five options, and `random.choice()` picks one from each list. That gives 5⁶ = 15,625 possible stories.

## 📌 Ideas to extend
- Add more options to each list, or new parts (e.g. *with whom*)
- Generate a whole paragraph of several sentences
- Ask the user for words to include, like a Mad Libs game
