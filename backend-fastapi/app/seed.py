"""Seed script: populates the Python track with the full topic list.

Run with: python -m app.seed
Safe to re-run -- it wipes and recreates all tables first.

Content style rules (per product feedback):
  - No literal "Theory:"/"Explanation:" labels baked into the text itself.
  - theory_text is a short, plain opening definition (1-2 sentences).
  - explanation_text is a longer, flowing, article-style passage (prose only,
    refers to "the code below" rather than embedding code inline).
  - example_code is a separate runnable snippet, rendered as its own block.
  - No em dashes anywhere in written content.
  - Example people are generic English names (John, James, Emma, etc.), never
    the user's own name or Indian names.
  - Quiz questions for a topic only test concepts that topic's own content
    actually taught -- nothing borrowed from a later topic.
"""
import json
from .database import Base, engine, SessionLocal
from .models import Track, Topic, PracticeSnippet, QuizQuestion
from .content_ai import AI_TOPICS_DATA
from .content_ml import ML_TOPICS_DATA
from .content_dl import DL_TOPICS_DATA
from .content_genai import GENAI_TOPICS_DATA
from .content_frameworks import FRAMEWORKS_TOPICS_DATA
from .content_prompt_engineering import PROMPT_ENGINEERING_TOPICS_DATA
from .content_sql import SQL_TOPICS_DATA


TOPICS_DATA = [
    {
        "order": 1,
        "title": "Variables & Data Types",
        "theory_text": (
            "A variable is a named container for a value, and Python decides what type "
            "of value it's holding automatically, based on what you assign to it."
        ),
        "explanation_text": (
            "Every program needs somewhere to hold the information it's working with, "
            "and in Python that's what a variable does. Unlike some languages where you "
            "have to announce ahead of time exactly what kind of data a box can hold, "
            "Python lets you just assign a value and figure out the type from what you "
            "put in it. This is called dynamic typing, and it's one of the reasons Python "
            "feels so quick to write in compared to something like Java or C++.\n\n"
            "Say you're building a simple profile for a user, as shown in the code below. "
            "Python looks at each value on the right side of the equals sign and decides "
            "the type on its own. A piece of text becomes a string (str). A whole number "
            "becomes an integer (int). A number with a decimal point becomes a floating "
            "point number (float). And True or False becomes a boolean (bool), of which "
            "there are exactly two possible values.\n\n"
            "If you're ever unsure what type something actually is while you're coding or "
            "debugging, Python gives you a direct way to check: wrap the variable in "
            "type(). This becomes especially useful once your programs get larger and "
            "you're combining values from different sources, because mixing types in the "
            "wrong way, like trying to add a string and a number directly, is one of the "
            "most common early bugs you'll run into.\n\n"
            "It's also worth knowing that variables in Python aren't fixed to their "
            "original type forever. You could reassign a variable to hold a completely "
            "different type of value later in the same program, and Python wouldn't "
            "complain. This flexibility is powerful, but it's also something to be careful "
            "with, since it means small typos or inconsistent naming can quietly change "
            "what type of data you're working with without an obvious error to catch it."
        ),
        "example_code": (
            "name = \"John\"\n"
            "age = 28\n"
            "height = 1.80\n"
            "is_employed = True\n\n"
            "print(name, type(name))\n"
            "print(age, type(age))"
        ),
        "practice": {
            "instructions": "Create three variables for a person: their name, their age, and their height in meters. Then print each one alongside its type, so you can see Python's type detection in action for yourself.",
            "starter_code": "name = \nage = \nheight = \n\nprint(name, type(name))\nprint(age, type(age))\nprint(height, type(height))\n",
            "solution_code": "name = \"James\"\nage = 28\nheight = 1.80\n\nprint(name, type(name))\nprint(age, type(age))\nprint(height, type(height))\n",
        },
        "quiz": [
            {
                "question": "What will type(5 / 2) return in Python 3?",
                "options": ["<class 'int'>", "<class 'float'>", "<class 'str'>", "Error"],
                "correct_index": 1,
                "explanation": "In Python 3, the / operator always returns a float, even when both operands are integers, so 5 / 2 gives 2.5.",
            },
            {
                "question": "If you write age = 28 and then later write age = \"twenty-eight\" in the same program, what happens?",
                "options": [
                    "Python throws an error because you can't change a variable's type",
                    "Python allows it, and age now holds a string",
                    "Python keeps age as an integer and ignores the second line",
                    "Python automatically converts \"twenty-eight\" into the number 28",
                ],
                "correct_index": 1,
                "explanation": "Variables aren't locked to their first type. Reassigning age to a string simply makes age a string from that point forward.",
            },
            {
                "question": "Which of these is a boolean value in Python?",
                "options": ["\"True\"", "1.0", "True", "yes"],
                "correct_index": 2,
                "explanation": "True (without quotes) is one of Python's two actual boolean values. \"True\" in quotes is just a string that happens to say True.",
            },
        ],
    },
    {
        "order": 2,
        "title": "Operators",
        "theory_text": (
            "Operators are symbols that perform an operation on one or more values, "
            "covering arithmetic, comparison, and logical categories."
        ),
        "explanation_text": (
            "Arithmetic operators handle basic math: addition, subtraction, "
            "multiplication, and division, plus two that surprise people early on. "
            "Floor division with // divides and rounds down to the nearest whole number, "
            "while the modulo operator % gives you the remainder of a division. Both show "
            "up constantly in real code, from pagination logic to checking whether a "
            "number is even.\n\n"
            "Comparison operators ask a yes or no question and always produce a boolean "
            "result. Equal to uses two equals signs, since a single equals sign is "
            "reserved for assignment. Not equal, greater than, less than, and their "
            "\"or equal to\" variants round out the set, as shown in the code below.\n\n"
            "Logical operators let you combine multiple conditions into one. and requires "
            "both sides to be true, or requires at least one side to be true, and not "
            "flips a boolean's value entirely. Python also short circuits these: in an and "
            "expression, if the first condition is already false, Python won't even bother "
            "checking the second one, since the overall result is already decided."
        ),
        "example_code": (
            "a, b = 17, 5\n"
            "print(a // b)   # floor division\n"
            "print(a % b)    # remainder\n\n"
            "age = 20\n"
            "print(age >= 18 and age < 65)"
        ),
        "practice": {
            "instructions": "Write a function is_leap_year(year) that returns True if the year is a leap year. A year is a leap year if it's divisible by 4, except years divisible by 100 are not leap years, unless they're also divisible by 400.",
            "starter_code": "def is_leap_year(year):\n    # your code here\n    pass\n\nprint(is_leap_year(2024))\nprint(is_leap_year(1900))\nprint(is_leap_year(2000))\n",
            "solution_code": "def is_leap_year(year):\n    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)\n\nprint(is_leap_year(2024))\nprint(is_leap_year(1900))\nprint(is_leap_year(2000))\n",
        },
        "quiz": [
            {
                "question": "What does 17 % 5 evaluate to?",
                "options": ["3.4", "2", "3", "0"],
                "correct_index": 1,
                "explanation": "The modulo operator returns the remainder of the division. 17 divided by 5 is 3 with a remainder of 2.",
            },
            {
                "question": "In the expression (age >= 18) and (score > 90), what happens if age >= 18 is False?",
                "options": [
                    "Python still checks score > 90 before deciding",
                    "Python skips checking score > 90, since the result is already False",
                    "Python raises an error",
                    "The expression automatically becomes True",
                ],
                "correct_index": 1,
                "explanation": "and short circuits. Once the first condition is False, the overall result can't be True, so Python doesn't bother evaluating the second condition.",
            },
        ],
    },
    {
        "order": 3,
        "title": "Strings & String Methods",
        "theory_text": (
            "A string is an immutable sequence of characters, and Python provides a "
            "large set of built-in methods for inspecting and transforming text."
        ),
        "explanation_text": (
            "Strings behave like a sequence, which means you can index into them to get a "
            "single character, or slice them to get a substring, using the same square "
            "bracket syntax you'd use with a list. Indexing starts at 0, and negative "
            "indexes count backward from the end, so -1 always refers to the last "
            "character.\n\n"
            "Strings come with many useful built-in methods. upper() and lower() change "
            "case, strip() removes leading and trailing whitespace, split() breaks a "
            "string into a list of pieces around a separator, and join() does the "
            "opposite, stitching a list of strings back together with a separator in "
            "between. replace() swaps out one substring for another wherever it appears.\n\n"
            "It's important to understand that strings are immutable. Calling a method "
            "like upper() doesn't change the original string in place, it returns a brand "
            "new string with the transformation applied. If you want to keep the result, "
            "you need to assign it to a variable, as shown in the code below.\n\n"
            "Finally, f-strings give you a clean way to embed variables and expressions "
            "directly inside a string, by prefixing the string with f and wrapping any "
            "expression in curly braces. This has largely replaced older formatting "
            "techniques because it's both more readable and less error prone."
        ),
        "example_code": (
            "name = \"  Emma  \"\n"
            "clean_name = name.strip()\n"
            "print(f\"Hello, {clean_name.upper()}!\")\n\n"
            "words = \"python,is,fun\".split(\",\")\n"
            "print(words)"
        ),
        "practice": {
            "instructions": "Write a function reverse_words(sentence) that takes a sentence and returns it with the order of the words reversed (not the letters). For example, 'Python is fun' should become 'fun is Python'.",
            "starter_code": "def reverse_words(sentence):\n    # your code here\n    pass\n\nprint(reverse_words(\"Python is fun\"))\n",
            "solution_code": "def reverse_words(sentence):\n    words = sentence.split()\n    return \" \".join(reversed(words))\n\nprint(reverse_words(\"Python is fun\"))\n",
        },
        "quiz": [
            {
                "question": "After running name = \"john\"; name.upper(), what is the value of name?",
                "options": ["\"JOHN\"", "\"john\"", "None", "An error occurs"],
                "correct_index": 1,
                "explanation": "Strings are immutable. upper() returns a new string rather than changing name in place, so name itself is still \"john\" unless you reassign it.",
            },
            {
                "question": "What does \"a,b,c\".split(\",\") return?",
                "options": ["\"abc\"", "['a', 'b', 'c']", "('a', 'b', 'c')", "{'a', 'b', 'c'}"],
                "correct_index": 1,
                "explanation": "split() breaks a string into a list of substrings around the given separator, returning ['a', 'b', 'c'].",
            },
        ],
    },
    {
        "order": 4,
        "title": "Control Flow (if/else, loops)",
        "theory_text": (
            "Control flow statements let a program make decisions and repeat actions, "
            "using if/elif/else for decisions and for/while loops for repetition."
        ),
        "explanation_text": (
            "Most of the useful things a program does involve either making a choice or "
            "doing something more than once, and that's exactly what control flow gives "
            "you. Python checks conditions with if, elif, and else, running whichever "
            "block matches first and skipping the rest. Unlike many languages, Python "
            "doesn't use curly braces to mark these blocks. It uses indentation, so "
            "consistent spacing isn't just a style choice, it's part of the syntax.\n\n"
            "Python checks the conditions from top to bottom and stops at the first one "
            "that's true, as shown in the grading example below. A for loop walks through "
            "a sequence item by item, while a while loop keeps running as long as a "
            "condition stays true, which is useful when you don't know in advance how "
            "many times you'll need to repeat something.\n\n"
            "Inside any loop, two keywords give you extra control. continue skips the "
            "rest of the current iteration and moves straight to the next one, while "
            "break exits the loop entirely, right away, even if the loop's condition "
            "would otherwise still be true."
        ),
        "example_code": (
            "score = 72\n"
            "if score >= 90:\n"
            "    grade = \"A\"\n"
            "elif score >= 70:\n"
            "    grade = \"B\"\n"
            "else:\n"
            "    grade = \"C\"\n\n"
            "for number in range(3):\n"
            "    print(number)"
        ),
        "practice": {
            "instructions": "Write a loop that checks numbers 1 through 15. For multiples of 3, print \"Fizz\". For multiples of 5, print \"Buzz\". For multiples of both, print \"FizzBuzz\". Otherwise, print the number itself.",
            "starter_code": "for i in range(1, 16):\n    # your logic here\n    pass\n",
            "solution_code": "for i in range(1, 16):\n    if i % 3 == 0 and i % 5 == 0:\n        print(\"FizzBuzz\")\n    elif i % 3 == 0:\n        print(\"Fizz\")\n    elif i % 5 == 0:\n        print(\"Buzz\")\n    else:\n        print(i)\n",
        },
        "quiz": [
            {
                "question": "What does break do inside a loop?",
                "options": ["Skips to the next iteration", "Exits the loop entirely", "Pauses the loop", "Restarts the loop from the beginning"],
                "correct_index": 1,
                "explanation": "break exits the nearest enclosing loop immediately. continue is what skips ahead to the next iteration instead.",
            },
            {
                "question": "In an if/elif/else chain, what happens once Python finds a condition that is True?",
                "options": [
                    "It runs that block, then checks the remaining conditions too",
                    "It runs that block and skips every condition after it",
                    "It runs every block whose condition is True",
                    "It raises an error if more than one condition is True",
                ],
                "correct_index": 1,
                "explanation": "Python stops at the first True condition, runs that block, and skips the rest of the chain entirely.",
            },
        ],
    },
    {
        "order": 5,
        "title": "Lists",
        "theory_text": (
            "A list is an ordered, mutable collection that can hold items of any type, "
            "accessed and changed using indexing and a set of built-in methods."
        ),
        "explanation_text": (
            "A list is one of the most commonly used structures in Python, since it can "
            "grow, shrink, and be reordered after it's created. You build one with square "
            "brackets, and like strings, you can index into it or slice out a sublist "
            "using the same bracket notation.\n\n"
            "Unlike strings, lists are mutable, meaning you can change them in place. "
            "append() adds a single item to the end, insert() places an item at a "
            "specific position, remove() deletes the first matching value, and pop() "
            "removes and returns an item by index, defaulting to the last one. sort() "
            "rearranges the list in place, while reverse() flips the order.\n\n"
            "A list can hold a mix of types at once, including other lists nested inside "
            "it, which is useful for representing grids or grouped data. Because lists "
            "are mutable, it's worth being careful when you assign one list to another "
            "variable, since both names will point to the same underlying list unless you "
            "explicitly make a copy."
        ),
        "example_code": (
            "fruits = [\"apple\", \"banana\"]\n"
            "fruits.append(\"cherry\")\n"
            "fruits.insert(1, \"mango\")\n"
            "print(fruits)\n"
            "print(fruits[-1])"
        ),
        "practice": {
            "instructions": "Write a function remove_duplicates(items) that returns a new list with duplicate values removed, keeping only the first occurrence of each item and preserving the original order.",
            "starter_code": "def remove_duplicates(items):\n    # your code here\n    pass\n\nprint(remove_duplicates([1, 2, 2, 3, 1, 4]))\n",
            "solution_code": "def remove_duplicates(items):\n    seen = []\n    for item in items:\n        if item not in seen:\n            seen.append(item)\n    return seen\n\nprint(remove_duplicates([1, 2, 2, 3, 1, 4]))\n",
        },
        "quiz": [
            {
                "question": "What's the difference between .append() and .extend() on a list?",
                "options": [
                    "They do exactly the same thing",
                    "append() adds one item, extend() adds each item from another iterable individually",
                    "append() only works with numbers",
                    "extend() can only be used once per list",
                ],
                "correct_index": 1,
                "explanation": "append() adds its argument as a single new item, even if that argument is itself a list. extend() instead adds each element of the given iterable separately.",
            },
            {
                "question": "What does my_list[-1] return?",
                "options": ["An error", "The first item", "The last item", "An empty list"],
                "correct_index": 2,
                "explanation": "Negative indexes count backward from the end of the list, so -1 refers to the last item.",
            },
        ],
    },
    {
        "order": 6,
        "title": "Tuples",
        "theory_text": (
            "A tuple is an ordered, immutable collection, typically used to group a "
            "fixed set of related values together."
        ),
        "explanation_text": (
            "A tuple looks similar to a list, but once created, its contents can't be "
            "changed, added to, or removed. You write one using parentheses instead of "
            "square brackets. This immutability is exactly the point: tuples are a good "
            "fit when you want to signal that a collection of values represents something "
            "fixed, like a pair of coordinates or a date made up of year, month, and day.\n\n"
            "Because tuples are immutable, Python can use them as dictionary keys, which "
            "lists can never be used for. Tuples also tend to be a little faster to work "
            "with than lists, precisely because Python doesn't need to account for them "
            "changing size.\n\n"
            "One of the most useful things you can do with a tuple is unpack it directly "
            "into multiple variables in one line, as shown below. This comes up constantly "
            "when a function needs to return more than one value, since returning a tuple "
            "lets the caller unpack the result into separate, clearly named variables."
        ),
        "example_code": (
            "point = (3, 7)\n"
            "x, y = point\n"
            "print(x, y)\n\n"
            "def min_max(numbers):\n"
            "    return min(numbers), max(numbers)\n\n"
            "lowest, highest = min_max([4, 1, 9, 2])\n"
            "print(lowest, highest)"
        ),
        "practice": {
            "instructions": "Write a function stats(numbers) that returns a tuple containing the minimum, maximum, and average of a list of numbers, then unpack the result into three separate variables and print them.",
            "starter_code": "def stats(numbers):\n    # your code here\n    pass\n\nlow, high, avg = stats([4, 8, 15, 16, 23])\nprint(low, high, avg)\n",
            "solution_code": "def stats(numbers):\n    return min(numbers), max(numbers), sum(numbers) / len(numbers)\n\nlow, high, avg = stats([4, 8, 15, 16, 23])\nprint(low, high, avg)\n",
        },
        "quiz": [
            {
                "question": "What happens if you try to change an item inside a tuple, like point[0] = 5?",
                "options": ["It works just like a list", "Python raises a TypeError", "The tuple becomes a list", "Nothing happens, silently"],
                "correct_index": 1,
                "explanation": "Tuples are immutable, so attempting to assign to an index raises a TypeError, since tuples don't support item assignment.",
            },
            {
                "question": "Why can a tuple be used as a dictionary key, while a list can't?",
                "options": [
                    "Tuples are shorter than lists",
                    "Tuples are immutable, which lists are not",
                    "Dictionaries only accept numbers as keys",
                    "There's no actual difference, both work fine",
                ],
                "correct_index": 1,
                "explanation": "Dictionary keys must be hashable, and only immutable types can be hashed reliably. Since tuples can't change after creation, they qualify, while lists don't.",
            },
        ],
    },
    {
        "order": 7,
        "title": "Dictionaries",
        "theory_text": (
            "A dictionary stores data as key-value pairs, letting you look up a value "
            "directly by its key instead of searching through a sequence."
        ),
        "explanation_text": (
            "A dictionary is built with curly braces, pairing each key with a value "
            "using a colon. Looking up a value is as simple as putting the key in square "
            "brackets, which is much faster than scanning through a list to find a "
            "matching item, especially as the collection grows larger.\n\n"
            "You can add a new key or update an existing one just by assigning to it. "
            "Deleting a key uses the del keyword. One subtlety worth knowing: accessing a "
            "key that doesn't exist with square brackets raises a KeyError, so when you're "
            "not sure a key is present, .get() is safer, since it returns None, or a "
            "default value you specify, instead of crashing.\n\n"
            "To work through an entire dictionary, .keys() gives you just the keys, "
            ".values() gives you just the values, and .items() gives you key-value pairs "
            "together, which is what you'll loop over most often when you need both at "
            "once."
        ),
        "example_code": (
            "ages = {\"John\": 28, \"Emma\": 34}\n"
            "ages[\"James\"] = 41\n"
            "print(ages.get(\"Sara\", \"not found\"))\n\n"
            "for name, age in ages.items():\n"
            "    print(name, age)"
        ),
        "practice": {
            "instructions": "Write a function char_count(text) that returns a dictionary mapping each character in the string to how many times it appears.",
            "starter_code": "def char_count(text):\n    # your code here\n    pass\n\nprint(char_count(\"banana\"))\n",
            "solution_code": "def char_count(text):\n    counts = {}\n    for ch in text:\n        counts[ch] = counts.get(ch, 0) + 1\n    return counts\n\nprint(char_count(\"banana\"))\n",
        },
        "quiz": [
            {
                "question": "What happens if you access a missing key with square brackets, like ages[\"Zoe\"], when \"Zoe\" isn't in the dictionary?",
                "options": ["It returns None", "It returns an empty string", "Python raises a KeyError", "It silently adds \"Zoe\" with a value of 0"],
                "correct_index": 2,
                "explanation": "Square bracket access requires the key to exist. If it doesn't, Python raises a KeyError. .get() is the safer alternative when a key might be missing.",
            },
            {
                "question": "What does .items() give you when looping over a dictionary?",
                "options": ["Just the keys", "Just the values", "Both the key and value together, as pairs", "A sorted list of keys"],
                "correct_index": 2,
                "explanation": ".items() yields each key paired with its value, which is why it's used whenever a loop needs both at once.",
            },
        ],
    },
    {
        "order": 8,
        "title": "Sets",
        "theory_text": (
            "A set is an unordered collection of unique values, useful whenever you need "
            "to eliminate duplicates or compare groups of items."
        ),
        "explanation_text": (
            "A set automatically keeps only one copy of each value, which makes it an "
            "easy way to strip duplicates out of a collection, just by converting it to a "
            "set. You can build one with curly braces or the set() function, as shown "
            "below.\n\n"
            "Sets support the kind of operations you'd expect from set theory in math. "
            "The union of two sets combines all their elements, the intersection gives "
            "you only what's shared between them, and the difference gives you what's in "
            "one set but not the other. These read naturally using the |, &, and - "
            "operators.\n\n"
            "Checking whether a value exists in a set with the in keyword is also "
            "significantly faster than checking membership in a list, especially as the "
            "collection grows, because of how sets are stored internally. This makes sets "
            "a good choice whenever membership testing is the main thing your code is "
            "doing."
        ),
        "example_code": (
            "a = {1, 2, 3, 4}\n"
            "b = {3, 4, 5, 6}\n"
            "print(a & b)   # intersection\n"
            "print(a | b)   # union\n"
            "print(a - b)   # difference"
        ),
        "practice": {
            "instructions": "Write a function common_elements(list1, list2) that returns a list of elements that appear in both input lists, with no duplicates, using sets.",
            "starter_code": "def common_elements(list1, list2):\n    # your code here\n    pass\n\nprint(common_elements([1, 2, 3, 4], [3, 4, 5]))\n",
            "solution_code": "def common_elements(list1, list2):\n    return list(set(list1) & set(list2))\n\nprint(common_elements([1, 2, 3, 4], [3, 4, 5]))\n",
        },
        "quiz": [
            {
                "question": "What does set([1, 2, 2, 3, 3, 3]) produce?",
                "options": ["[1, 2, 2, 3, 3, 3]", "{1, 2, 3}", "(1, 2, 3)", "An error, since sets can't be built from lists"],
                "correct_index": 1,
                "explanation": "Converting a list to a set automatically removes duplicates, keeping only one copy of each unique value.",
            },
            {
                "question": "What does the & operator do between two sets?",
                "options": ["Combines all elements from both", "Returns elements present in both sets", "Returns elements only in the first set", "Checks if the sets are equal"],
                "correct_index": 1,
                "explanation": "& computes the intersection, giving back only the elements that appear in both sets.",
            },
        ],
    },
    {
        "order": 9,
        "title": "Functions",
        "theory_text": (
            "A function is a reusable, named block of code defined with def, which can "
            "accept inputs through parameters and send a result back with return."
        ),
        "explanation_text": (
            "Once your programs grow beyond a few lines, you'll find yourself wanting to "
            "run the same logic in more than one place, and rewriting it each time is "
            "both tedious and error prone. Functions solve this by letting you package a "
            "piece of logic once and call it by name whenever you need it.\n\n"
            "As the code below shows, the first line defines the function and names its "
            "parameters. A parameter can be given a default value, so if a caller doesn't "
            "supply one, Python falls back to that default automatically.\n\n"
            "It's worth being clear on the difference between return and print inside a "
            "function. print simply displays something to the screen, and the function "
            "gives nothing back to whoever called it. return actually hands a value back, "
            "which means you can store it in a variable, pass it into another function, "
            "or use it however you like, rather than just seeing it printed once."
        ),
        "example_code": (
            "def greet(name, greeting=\"Hello\"):\n"
            "    return f\"{greeting}, {name}!\"\n\n"
            "print(greet(\"Emma\"))\n"
            "print(greet(\"Emma\", \"Hi\"))"
        ),
        "practice": {
            "instructions": "Write a function is_palindrome(s) that returns True if the string reads the same forwards and backwards, ignoring letter case, and False otherwise.",
            "starter_code": "def is_palindrome(s):\n    # your code here\n    pass\n\nprint(is_palindrome(\"Racecar\"))\nprint(is_palindrome(\"hello\"))\n",
            "solution_code": "def is_palindrome(s):\n    cleaned = s.lower()\n    return cleaned == cleaned[::-1]\n\nprint(is_palindrome(\"Racecar\"))\nprint(is_palindrome(\"hello\"))\n",
        },
        "quiz": [
            {
                "question": "What's the key difference between return and print inside a function?",
                "options": [
                    "They're identical in every way",
                    "print hands a usable value back to the caller, return only displays it",
                    "return hands a usable value back to the caller, print only displays it",
                    "print can only be used once per function",
                ],
                "correct_index": 2,
                "explanation": "return passes a value back to wherever the function was called, so it can be stored or reused. print just displays text and gives nothing back.",
            },
            {
                "question": "If a parameter is given a default value, like greeting=\"Hello\", what happens if the caller doesn't supply that argument?",
                "options": ["Python raises an error", "The parameter is set to None", "Python uses the default value automatically", "The function simply skips running"],
                "correct_index": 2,
                "explanation": "A default value is only ever used as a fallback. If the caller doesn't provide that argument, Python uses the default instead of raising an error.",
            },
        ],
    },
    {
        "order": 10,
        "title": "Lambda Functions",
        "theory_text": (
            "A lambda is a small, anonymous function written as a single expression, "
            "typically used where a full function definition would be overkill."
        ),
        "explanation_text": (
            "Sometimes you need a tiny function just for a moment, often as an argument "
            "to another function, and writing a whole def block for it feels like "
            "overhead. A lambda lets you write that function inline, in a single line, "
            "without giving it a name.\n\n"
            "The syntax is lambda followed by its parameters, a colon, and a single "
            "expression whose result is automatically returned. A lambda can't contain "
            "multiple statements or things like if/else blocks the way a regular function "
            "can, it's strictly limited to one expression.\n\n"
            "The most common place you'll see lambdas is as the key argument to sorted(), "
            "telling Python exactly what to sort by, or inside filter() and map(), which "
            "apply a function across every item in a collection. Anything a lambda can do, "
            "a regular named function could also do, lambdas are just a shorthand for "
            "cases where defining a whole function feels unnecessary."
        ),
        "example_code": (
            "people = [(\"John\", 28), (\"Emma\", 22), (\"James\", 35)]\n"
            "people.sort(key=lambda person: person[1])\n"
            "print(people)"
        ),
        "practice": {
            "instructions": "Using filter() and a lambda, write code that produces a list of only the even numbers from the list [1, 2, 3, 4, 5, 6, 7, 8].",
            "starter_code": "numbers = [1, 2, 3, 4, 5, 6, 7, 8]\nevens = []  # replace with filter + lambda\nprint(evens)\n",
            "solution_code": "numbers = [1, 2, 3, 4, 5, 6, 7, 8]\nevens = list(filter(lambda x: x % 2 == 0, numbers))\nprint(evens)\n",
        },
        "quiz": [
            {
                "question": "What can a lambda function's body contain?",
                "options": ["Any number of statements", "Exactly one expression", "A for loop only", "Nothing, lambdas are always empty"],
                "correct_index": 1,
                "explanation": "A lambda is restricted to a single expression, whose result becomes the return value automatically, unlike a regular function which can contain multiple statements.",
            },
            {
                "question": "Why might you write people.sort(key=lambda person: person[1]) instead of a named function?",
                "options": [
                    "Lambdas run faster than named functions",
                    "It's a quick way to define the sort key inline without a separate function",
                    "sort() only accepts lambdas, never named functions",
                    "It changes the people list into a dictionary",
                ],
                "correct_index": 1,
                "explanation": "A lambda lets you define simple, one-off logic like a sort key directly where it's used, without the overhead of defining and naming a separate function elsewhere.",
            },
        ],
    },
    {
        "order": 11,
        "title": "*args and **kwargs",
        "theory_text": (
            "*args and **kwargs let a function accept a flexible, unknown number of "
            "positional and keyword arguments, and can also unpack existing collections "
            "into a function call."
        ),
        "explanation_text": (
            "Sometimes you don't know in advance how many arguments a function should "
            "accept. *args gathers any extra positional arguments into a tuple inside the "
            "function, while **kwargs gathers any extra keyword arguments into a "
            "dictionary. The names args and kwargs are just convention, what actually "
            "matters is the * and ** symbols in front of them.\n\n"
            "These same symbols work in reverse too. If you already have a list, you can "
            "unpack it directly into a function call by putting a single * in front of "
            "it, spreading its items out as separate positional arguments. The same idea "
            "applies to a dictionary with **, spreading its key-value pairs out as "
            "separate keyword arguments.\n\n"
            "When a function definition mixes regular parameters with *args and "
            "**kwargs, there's a required order: regular positional parameters come "
            "first, then *args, then any keyword-only parameters, and **kwargs always "
            "comes last."
        ),
        "example_code": (
            "def describe(**kwargs):\n"
            "    for key, value in kwargs.items():\n"
            "        print(f\"{key}: {value}\")\n\n"
            "describe(city=\"London\", occupation=\"Engineer\")\n\n"
            "numbers = [1, 2, 3]\n"
            "print(*numbers)"
        ),
        "practice": {
            "instructions": "Write a function average(*numbers) that accepts any number of numeric arguments and returns their average.",
            "starter_code": "def average(*numbers):\n    # your code here\n    pass\n\nprint(average(2, 4, 6))\nprint(average(10, 20, 30, 40))\n",
            "solution_code": "def average(*numbers):\n    return sum(numbers) / len(numbers)\n\nprint(average(2, 4, 6))\nprint(average(10, 20, 30, 40))\n",
        },
        "quiz": [
            {
                "question": "Inside a function defined with def f(*args), what type is args?",
                "options": ["A list", "A dictionary", "A tuple", "A set"],
                "correct_index": 2,
                "explanation": "*args collects any extra positional arguments into a tuple, which you can then loop over or index into like any other tuple.",
            },
            {
                "question": "If you have my_list = [1, 2, 3] and call some_func(*my_list), what happens?",
                "options": [
                    "my_list is passed as a single list argument",
                    "Each element of my_list is passed as its own separate positional argument",
                    "Python raises an error",
                    "Only the first element is passed",
                ],
                "correct_index": 1,
                "explanation": "The * unpacks the list, spreading its elements out as individual positional arguments to the function, rather than passing the list as one single argument.",
            },
        ],
    },
    {
        "order": 12,
        "title": "List & Dict Comprehensions",
        "theory_text": (
            "A comprehension is a compact way to build a new list, dictionary, or set in "
            "a single line by looping over an existing iterable, optionally filtering it."
        ),
        "explanation_text": (
            "By this point you've likely written a for loop that builds up a list one "
            "item at a time using .append(). Comprehensions let you express that same "
            "idea more compactly, and once you're comfortable reading them, often more "
            "clearly too.\n\n"
            "Reading the first example below left to right: for each x in range(5), "
            "compute x squared, and collect all of those results into a new list. It's "
            "doing exactly what a for loop with .append() would do, just in one line.\n\n"
            "You can also filter which items get included, by adding an if condition at "
            "the end. Python still loops over every item, but only keeps the ones where "
            "the condition turns out to be true.\n\n"
            "The same pattern works for dictionaries, just with a key and a value instead "
            "of a single expression, built in exactly the same compact style as the list "
            "version."
        ),
        "example_code": (
            "squares = [x**2 for x in range(5)]\n"
            "print(squares)\n\n"
            "evens = [x for x in range(10) if x % 2 == 0]\n"
            "print(evens)\n\n"
            "squares_map = {x: x**2 for x in range(5)}\n"
            "print(squares_map)"
        ),
        "practice": {
            "instructions": "Using a single list comprehension, build a list of the squares of only the odd numbers from 1 to 10.",
            "starter_code": "result = []  # replace with a comprehension\nprint(result)\n",
            "solution_code": "result = [x**2 for x in range(1, 11) if x % 2 != 0]\nprint(result)\n",
        },
        "quiz": [
            {
                "question": "What does [x for x in range(5) if x % 2 == 0] produce?",
                "options": ["[0, 1, 2, 3, 4]", "[0, 2, 4]", "[1, 3]", "[2, 4]"],
                "correct_index": 1,
                "explanation": "The condition filters range(5), which is 0 through 4, down to only the even numbers, giving [0, 2, 4].",
            },
            {
                "question": "What's the main advantage of a comprehension over a for loop with .append()?",
                "options": ["It runs on a different part of the computer's memory", "It can only be used with numbers", "It expresses the same list-building logic more compactly", "It removes the need for a condition entirely"],
                "correct_index": 2,
                "explanation": "A comprehension builds the same kind of result as a for loop with .append(), just expressed more compactly in a single line.",
            },
        ],
    },
    {
        "order": 13,
        "title": "OOP Basics (Classes & Objects)",
        "theory_text": (
            "A class is a blueprint for creating objects, and object-oriented "
            "programming is the practice of grouping related data and behavior together "
            "inside one."
        ),
        "explanation_text": (
            "Up to now, you've been working with data and functions as separate things. "
            "Object-oriented programming changes that by letting you bundle data (called "
            "attributes) and the behavior that acts on that data (called methods) into a "
            "single structure called a class. Once you define a class, you can create as "
            "many individual instances, or objects, from it as you like, each with its own "
            "copy of the data.\n\n"
            "The __init__ method is special, as the code below shows. Python calls it "
            "automatically the moment you create a new instance, which is why it's often "
            "called the constructor. Inside it, assigning to self.name stores the value "
            "passed in as part of this particular object, so every instance you create can "
            "have different data, even though they all share the exact same methods.\n\n"
            "self deserves a closer look, because it tends to confuse people early on. It "
            "isn't a special keyword the way def or class is. By convention, it's simply "
            "the name given to the first parameter of every method, and Python "
            "automatically fills it in with a reference to whichever object the method "
            "was called on."
        ),
        "example_code": (
            "class Dog:\n"
            "    def __init__(self, name, breed):\n"
            "        self.name = name\n"
            "        self.breed = breed\n\n"
            "    def bark(self):\n"
            "        return f\"{self.name} says Woof!\"\n\n"
            "rex = Dog(\"Rex\", \"Labrador\")\n"
            "print(rex.bark())"
        ),
        "practice": {
            "instructions": "Create a class BankAccount with a balance that starts at 0, a deposit(amount) method, and a withdraw(amount) method that refuses to let the balance go negative.",
            "starter_code": "class BankAccount:\n    def __init__(self):\n        self.balance = 0\n\n    def deposit(self, amount):\n        pass\n\n    def withdraw(self, amount):\n        pass\n\nacc = BankAccount()\nacc.deposit(100)\nacc.withdraw(30)\nprint(acc.balance)\n",
            "solution_code": "class BankAccount:\n    def __init__(self):\n        self.balance = 0\n\n    def deposit(self, amount):\n        self.balance += amount\n\n    def withdraw(self, amount):\n        if amount <= self.balance:\n            self.balance -= amount\n        else:\n            print(\"Insufficient funds\")\n\nacc = BankAccount()\nacc.deposit(100)\nacc.withdraw(30)\nprint(acc.balance)\n",
        },
        "quiz": [
            {
                "question": "What is self in a Python class method?",
                "options": ["A reserved keyword built into Python", "A conventional name for a reference to the current instance", "The name of the class itself", "An optional parameter that can always be left out"],
                "correct_index": 1,
                "explanation": "self is just a conventional name. Python automatically passes it as the first argument to a method, as a reference to the current instance.",
            },
            {
                "question": "When is a class's __init__ method called?",
                "options": ["Every time any method on the object is called", "Only when you call it directly by name", "Automatically, the moment a new instance is created", "Never, unless you explicitly request it"],
                "correct_index": 2,
                "explanation": "__init__ runs automatically as soon as you create a new instance of the class.",
            },
        ],
    },
    {
        "order": 14,
        "title": "Inheritance & Polymorphism",
        "theory_text": (
            "Inheritance lets one class reuse and extend the attributes and methods of "
            "another, while polymorphism lets different classes respond to the same "
            "method call in their own way."
        ),
        "explanation_text": (
            "Rather than writing similar classes from scratch each time, inheritance lets "
            "you define a general base class and then create more specific child classes "
            "that automatically pick up everything the base class offers. A child class "
            "can also override a method it inherits, replacing the base version with its "
            "own behavior.\n\n"
            "In the code below, Cat inherits from Animal, picking up its __init__ for "
            "free, but overrides speak() with its own version. The super() function lets "
            "a child class call the base class's version of a method, which is useful "
            "when you want to extend behavior rather than replace it entirely.\n\n"
            "Polymorphism is what makes this genuinely useful. If you have a list "
            "containing different kinds of Animal, you can call .speak() on each one "
            "without caring exactly which subclass it is. Python simply calls whichever "
            "version of speak() belongs to that particular object, which is what lets "
            "code work generically across related but distinct classes."
        ),
        "example_code": (
            "class Animal:\n"
            "    def __init__(self, name):\n"
            "        self.name = name\n\n"
            "    def speak(self):\n"
            "        return f\"{self.name} makes a sound\"\n\n"
            "class Cat(Animal):\n"
            "    def speak(self):\n"
            "        return f\"{self.name} says Meow\"\n\n"
            "for animal in [Animal(\"Generic\"), Cat(\"Whiskers\")]:\n"
            "    print(animal.speak())"
        ),
        "practice": {
            "instructions": "Create a base class Shape with a method area() that returns 0. Create a subclass Square that overrides area() to return the square of its side length, given in its constructor.",
            "starter_code": "class Shape:\n    def area(self):\n        return 0\n\nclass Square(Shape):\n    def __init__(self, side):\n        self.side = side\n    # override area() here\n\nsq = Square(4)\nprint(sq.area())\n",
            "solution_code": "class Shape:\n    def area(self):\n        return 0\n\nclass Square(Shape):\n    def __init__(self, side):\n        self.side = side\n\n    def area(self):\n        return self.side ** 2\n\nsq = Square(4)\nprint(sq.area())\n",
        },
        "quiz": [
            {
                "question": "If Cat inherits from Animal and overrides speak(), which version runs when you call a Cat instance's .speak()?",
                "options": ["Animal's version, always", "Cat's version, since it overrides the inherited one", "Both versions run, one after the other", "Neither, it raises an error"],
                "correct_index": 1,
                "explanation": "When a subclass overrides a method, calling that method on an instance of the subclass uses the overridden version, not the base class's original.",
            },
            {
                "question": "What does polymorphism allow you to do?",
                "options": [
                    "Call the same method name on different objects and have each respond in its own way",
                    "Create a class without any methods",
                    "Prevent a class from being inherited",
                    "Turn a method into a variable",
                ],
                "correct_index": 0,
                "explanation": "Polymorphism lets code call the same method name across different but related classes, with each object responding according to its own class's implementation.",
            },
        ],
    },
    {
        "order": 15,
        "title": "Encapsulation & Magic Methods",
        "theory_text": (
            "Encapsulation controls how a class's internal data is accessed from "
            "outside it, and magic methods let a custom class integrate with Python's "
            "built-in behavior, like printing or comparison."
        ),
        "explanation_text": (
            "Python doesn't have truly private attributes the way some languages do. "
            "Instead, it relies on naming conventions. A single leading underscore, like "
            "_balance, signals that an attribute is meant for internal use and shouldn't "
            "be touched directly from outside the class, even though nothing technically "
            "stops you. A double leading underscore triggers name mangling, making it "
            "noticeably harder, though still not impossible, to access from outside.\n\n"
            "Magic methods, also called dunder methods because of their double "
            "underscores, let your class hook into Python's built-in operations. "
            "Defining __str__ controls what gets shown when you print an instance, "
            "instead of the default, unhelpful object representation. Defining __eq__ "
            "controls what happens when two instances are compared with ==, letting you "
            "decide what \"equal\" actually means for your class, as shown below.\n\n"
            "Without these magic methods, printing an object or comparing two of them "
            "falls back to Python's defaults, which usually aren't very useful for a "
            "custom class, since they just report identity rather than anything "
            "meaningful about the data inside."
        ),
        "example_code": (
            "class Point:\n"
            "    def __init__(self, x, y):\n"
            "        self.x = x\n"
            "        self.y = y\n\n"
            "    def __str__(self):\n"
            "        return f\"Point({self.x}, {self.y})\"\n\n"
            "    def __eq__(self, other):\n"
            "        return self.x == other.x and self.y == other.y\n\n"
            "p1 = Point(1, 2)\n"
            "print(p1)\n"
            "print(p1 == Point(1, 2))"
        ),
        "practice": {
            "instructions": "Add __str__ and __eq__ methods to a Rectangle class (with width and height attributes) so that printing an instance shows its dimensions, and two rectangles with the same width and height compare as equal.",
            "starter_code": "class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n    # add __str__ and __eq__ here\n\nr1 = Rectangle(3, 4)\nr2 = Rectangle(3, 4)\nprint(r1)\nprint(r1 == r2)\n",
            "solution_code": "class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def __str__(self):\n        return f\"Rectangle({self.width}x{self.height})\"\n\n    def __eq__(self, other):\n        return self.width == other.width and self.height == other.height\n\nr1 = Rectangle(3, 4)\nr2 = Rectangle(3, 4)\nprint(r1)\nprint(r1 == r2)\n",
        },
        "quiz": [
            {
                "question": "What does a leading single underscore, like _balance, signal about an attribute?",
                "options": [
                    "It's completely inaccessible from outside the class",
                    "It's a convention meaning \"internal use\", but it's not actually enforced",
                    "It must be a number",
                    "It automatically becomes read-only",
                ],
                "correct_index": 1,
                "explanation": "Python relies on convention rather than enforcement here. A single underscore signals internal use, but nothing technically prevents outside access.",
            },
            {
                "question": "What does defining __eq__ on a class let you control?",
                "options": ["How instances are printed", "What happens when two instances are compared with ==", "How many attributes the class can have", "Whether the class can be inherited from"],
                "correct_index": 1,
                "explanation": "__eq__ defines what equality means for your class, letting == compare instances based on their actual data rather than just identity.",
            },
        ],
    },
    {
        "order": 16,
        "title": "Abstraction",
        "theory_text": (
            "Abstraction means exposing only the relevant details of an object while "
            "hiding its internal implementation, typically enforced in Python with "
            "abstract base classes that define what a subclass must implement without "
            "saying how."
        ),
        "explanation_text": (
            "When you use a list's .append() method, you don't need to know how "
            "Python manages the underlying memory to grow that list. You just need to "
            "know that calling .append() adds an item. That's abstraction in "
            "practice: a simple, well-defined way to use something, with the messy "
            "implementation details hidden behind it.\n\n"
            "Python supports this directly in object-oriented code through the abc "
            "module, short for abstract base classes. A class that inherits from ABC "
            "and marks one or more of its methods with the @abstractmethod decorator "
            "becomes a kind of template: it defines what methods any subclass must "
            "implement, without providing an implementation itself. Trying to create "
            "an instance of the abstract class directly, or of a subclass that hasn't "
            "implemented every abstract method, raises an error.\n\n"
            "This is particularly useful when different classes need to guarantee "
            "they all support the same basic set of operations, even though each one "
            "implements those operations completely differently underneath. A Shape "
            "abstract class might require every subclass to implement an area() "
            "method, without saying anything about how a Circle should calculate its "
            "area versus how a Square should calculate its, as shown below.\n\n"
            "Abstraction is closely related to, but distinct from, encapsulation. "
            "Encapsulation is about restricting direct access to an object's internal "
            "data. Abstraction is about simplifying how that object is used, by "
            "exposing a clear set of methods and hiding the complexity of how they "
            "work, whether or not that underlying data happens to be restricted."
        ),
        "example_code": (
            "from abc import ABC, abstractmethod\n\n"
            "class Shape(ABC):\n"
            "    @abstractmethod\n"
            "    def area(self):\n"
            "        pass\n\n"
            "class Circle(Shape):\n"
            "    def __init__(self, radius):\n"
            "        self.radius = radius\n\n"
            "    def area(self):\n"
            "        return 3.14159 * self.radius ** 2\n\n"
            "class Square(Shape):\n"
            "    def __init__(self, side):\n"
            "        self.side = side\n\n"
            "    def area(self):\n"
            "        return self.side ** 2\n\n"
            "shapes = [Circle(3), Square(4)]\n"
            "for shape in shapes:\n"
            "    print(shape.area())"
        ),
        "practice": {
            "instructions": "Create an abstract class Vehicle with an abstract method fuel_type(). Then create two subclasses, Car and MotorBike, each implementing fuel_type() to return a different string. Create one instance of each and print its fuel type.",
            "starter_code": "from abc import ABC, abstractmethod\n\nclass Vehicle(ABC):\n    # add an abstract method fuel_type here\n    pass\n\n# define Car and MotorBike subclasses here\n",
            "solution_code": "from abc import ABC, abstractmethod\n\nclass Vehicle(ABC):\n    @abstractmethod\n    def fuel_type(self):\n        pass\n\nclass Car(Vehicle):\n    def fuel_type(self):\n        return \"Petrol\"\n\nclass MotorBike(Vehicle):\n    def fuel_type(self):\n        return \"Petrol\"\n\ncar = Car()\nbike = MotorBike()\nprint(car.fuel_type())\nprint(bike.fuel_type())\n",
        },
        "quiz": [
            {
                "question": "What does abstraction mean in the context of object-oriented programming?",
                "options": [
                    "Restricting direct access to an object's internal data",
                    "Exposing only the relevant details of an object's behavior while hiding how it's actually implemented",
                    "Allowing a class to inherit from multiple parent classes",
                    "Converting one data type into another",
                ],
                "correct_index": 1,
                "explanation": "Abstraction is about presenting a simple, well-defined way to use an object while hiding the underlying implementation details, distinct from encapsulation's focus on restricting data access.",
            },
            {
                "question": "What happens if you try to instantiate a subclass of an ABC that hasn't implemented all of its abstract methods?",
                "options": [
                    "It works fine, the missing methods just do nothing",
                    "Python raises an error, since every abstract method must be implemented before the class can be instantiated",
                    "The subclass automatically inherits a default implementation",
                    "It silently converts the subclass into an abstract class itself",
                ],
                "correct_index": 1,
                "explanation": "A class inheriting from ABC cannot be instantiated, directly or through a subclass, until every method marked with @abstractmethod has been given a concrete implementation.",
            },
        ],
    },
    {
        "order": 17,
        "title": "Exception Handling",
        "theory_text": (
            "try/except lets a program catch and respond to runtime errors instead of "
            "crashing entirely when something goes wrong."
        ),
        "explanation_text": (
            "Without exception handling, a runtime error, like dividing by zero or "
            "converting invalid text to a number, stops your entire program immediately. "
            "Wrapping risky code in a try block lets you catch that error in an except "
            "block instead, and decide how to respond, rather than letting the whole "
            "program crash.\n\n"
            "You can catch specific exception types, like ZeroDivisionError or "
            "ValueError, which is almost always better than catching every possible "
            "error with a bare except, since catching everything can hide real bugs you "
            "didn't anticipate. A finally block, if you include one, always runs "
            "afterward, whether or not an exception occurred, which makes it useful for "
            "cleanup code.\n\n"
            "You can also raise your own exceptions deliberately with the raise keyword, "
            "which is useful when your own code detects an invalid situation that callers "
            "need to know about, rather than letting it fail silently or produce a "
            "confusing result further down the line."
        ),
        "example_code": (
            "def safe_divide(a, b):\n"
            "    try:\n"
            "        return a / b\n"
            "    except ZeroDivisionError:\n"
            "        print(\"Can't divide by zero\")\n"
            "        return None\n\n"
            "print(safe_divide(10, 2))\n"
            "print(safe_divide(10, 0))"
        ),
        "practice": {
            "instructions": "Write a function parse_age(text) that tries to convert text into an integer and return it. If the conversion fails (raises a ValueError), catch it and return None instead.",
            "starter_code": "def parse_age(text):\n    # your code here\n    pass\n\nprint(parse_age(\"28\"))\nprint(parse_age(\"abc\"))\n",
            "solution_code": "def parse_age(text):\n    try:\n        return int(text)\n    except ValueError:\n        return None\n\nprint(parse_age(\"28\"))\nprint(parse_age(\"abc\"))\n",
        },
        "quiz": [
            {
                "question": "Why is catching a specific exception type, like except ValueError, usually better than a bare except?",
                "options": [
                    "A bare except runs faster",
                    "Catching specific types avoids silently hiding unrelated bugs you didn't anticipate",
                    "Bare except is not allowed in Python",
                    "There's no real difference",
                ],
                "correct_index": 1,
                "explanation": "A bare except catches every possible error, including ones you didn't expect, which can hide real bugs. Catching a specific type only handles the error you actually planned for.",
            },
            {
                "question": "When does code inside a finally block run?",
                "options": ["Only if an exception occurred", "Only if no exception occurred", "Always, whether or not an exception occurred", "Never, unless explicitly called"],
                "correct_index": 2,
                "explanation": "finally always runs after the try block, regardless of whether an exception was raised and caught, which is why it's used for cleanup actions.",
            },
        ],
    },
    {
        "order": 18,
        "title": "File I/O",
        "theory_text": (
            "Python reads and writes files using open(), and the with statement ensures "
            "a file is properly closed once you're done with it."
        ),
        "explanation_text": (
            "Working with files starts with open(), which takes a filename and a mode "
            "telling Python what you intend to do: \"r\" for reading, \"w\" for writing "
            "(which overwrites existing content), and \"a\" for appending to the end of "
            "an existing file without erasing what's already there.\n\n"
            "The with statement, shown below, is the standard way to open a file, "
            "because it automatically closes the file for you once the indented block "
            "finishes, even if an error happens partway through. Forgetting to close a "
            "file can lead to data not being fully written or resources being tied up "
            "longer than necessary.\n\n"
            "Once a file is open for reading, .read() pulls in the entire contents as one "
            "string, while .readlines() gives you a list of lines, and simply looping "
            "over the file object directly gives you one line at a time, which is more "
            "memory efficient for large files. Writing text out uses .write(), which "
            "doesn't add a newline automatically, so you'll often need to include one "
            "yourself."
        ),
        "example_code": (
            "with open(\"notes.txt\", \"w\") as f:\n"
            "    f.write(\"first line\\n\")\n"
            "    f.write(\"second line\\n\")\n\n"
            "with open(\"notes.txt\", \"r\") as f:\n"
            "    for line in f:\n"
            "        print(line.strip())"
        ),
        "practice": {
            "instructions": "Write a function count_lines(filename) that opens a file and returns the number of lines it contains. Test it by first writing a small file, then counting its lines.",
            "starter_code": "def count_lines(filename):\n    # your code here\n    pass\n\nwith open(\"sample.txt\", \"w\") as f:\n    f.write(\"one\\ntwo\\nthree\\n\")\n\nprint(count_lines(\"sample.txt\"))\n",
            "solution_code": "def count_lines(filename):\n    with open(filename, \"r\") as f:\n        return len(f.readlines())\n\nwith open(\"sample.txt\", \"w\") as f:\n    f.write(\"one\\ntwo\\nthree\\n\")\n\nprint(count_lines(\"sample.txt\"))\n",
        },
        "quiz": [
            {
                "question": "Why is it recommended to open files using the with statement?",
                "options": [
                    "It's the only way Python allows files to be opened",
                    "It automatically closes the file afterward, even if an error occurs",
                    "It makes files open faster",
                    "It converts the file into a string automatically",
                ],
                "correct_index": 1,
                "explanation": "with guarantees the file gets closed once the block finishes, whether it completes normally or an exception interrupts it, which prevents resource leaks.",
            },
            {
                "question": "What happens if you open a file with mode \"w\" and the file already has content?",
                "options": ["The new content is added to the end", "Python raises an error", "The existing content is overwritten", "Nothing happens until you call .write()"],
                "correct_index": 2,
                "explanation": "\"w\" mode truncates the file first, erasing existing content, before writing begins. \"a\" mode is what you'd use to add to the end instead.",
            },
        ],
    },
    {
        "order": 19,
        "title": "Modules & Packages",
        "theory_text": (
            "A module is a file of reusable Python code, and a package is a folder of "
            "related modules, both brought into a program with the import statement."
        ),
        "explanation_text": (
            "As programs grow, it makes sense to split code across multiple files rather "
            "than keeping everything in one. Any Python file can be imported as a "
            "module in another file, letting you reuse functions and classes without "
            "copying code around. Python's standard library ships with many useful "
            "modules ready to use, like math for mathematical functions, random for "
            "generating random values, and datetime for working with dates and times.\n\n"
            "import brings in an entire module, after which you access its contents with "
            "a dot, like math.sqrt(). from module import name brings in just one "
            "specific piece directly, so you can use it without the module prefix. You "
            "can also rename something as you import it using as, which is common for "
            "long module names.\n\n"
            "A package is simply a folder containing multiple related modules, along "
            "with a special file called __init__.py that tells Python to treat the "
            "folder as an importable package. This is how larger projects stay organized, "
            "grouping related functionality into folders instead of one long file."
        ),
        "example_code": (
            "import math\n"
            "import random\n\n"
            "print(math.sqrt(16))\n"
            "print(random.randint(1, 6))"
        ),
        "practice": {
            "instructions": "Write a function roll_die() that uses the random module to return a random integer between 1 and 6, inclusive, simulating a six-sided die.",
            "starter_code": "import random\n\ndef roll_die():\n    # your code here\n    pass\n\nprint(roll_die())\n",
            "solution_code": "import random\n\ndef roll_die():\n    return random.randint(1, 6)\n\nprint(roll_die())\n",
        },
        "quiz": [
            {
                "question": "What's the difference between import math and from math import sqrt?",
                "options": [
                    "They're exactly the same",
                    "import math requires math.sqrt(), while from math import sqrt lets you call sqrt() directly",
                    "from math import sqrt imports the entire module",
                    "import math only works with numbers",
                ],
                "correct_index": 1,
                "explanation": "import math brings in the whole module, so you access its contents with a dot prefix. from math import sqrt brings in just that one function, usable directly by name.",
            },
            {
                "question": "What is __init__.py used for in a package?",
                "options": [
                    "It stores the package's test cases",
                    "It marks a folder as an importable Python package",
                    "It's required only for the main entry point file",
                    "It automatically runs every function in the package",
                ],
                "correct_index": 1,
                "explanation": "__init__.py signals to Python that a folder should be treated as a package, letting its modules be imported as part of it.",
            },
        ],
    },
    {
        "order": 21,
        "title": "Iterators & Generators",
        "theory_text": (
            "An iterator produces items one at a time on demand, and a generator is a "
            "convenient way to build one using the yield keyword."
        ),
        "explanation_text": (
            "A for loop in Python actually relies on something called the iterator "
            "protocol behind the scenes: it repeatedly asks the object for its next item "
            "until there are none left. Lists, strings, and dictionaries all support this "
            "automatically, which is why you can loop over them directly.\n\n"
            "A generator function looks almost like a regular function, but instead of "
            "return, it uses yield to produce one value at a time, pausing its own "
            "execution in between. Each time it's asked for the next value, it picks up "
            "right where it left off, rather than starting over.\n\n"
            "The real benefit shows up with large or even infinite sequences. Building a "
            "full list of a million items in memory all at once can be wasteful if you "
            "only need to process them one at a time. A generator computes each value "
            "lazily, only when it's actually needed, which can save a significant amount "
            "of memory."
        ),
        "example_code": (
            "def squares_up_to(n):\n"
            "    for i in range(n):\n"
            "        yield i ** 2\n\n"
            "for value in squares_up_to(5):\n"
            "    print(value)"
        ),
        "practice": {
            "instructions": "Write a generator function fibonacci(n) that yields the first n numbers in the Fibonacci sequence (0, 1, 1, 2, 3, 5, ...).",
            "starter_code": "def fibonacci(n):\n    # your code here\n    pass\n\nfor num in fibonacci(8):\n    print(num)\n",
            "solution_code": "def fibonacci(n):\n    a, b = 0, 1\n    for _ in range(n):\n        yield a\n        a, b = b, a + b\n\nfor num in fibonacci(8):\n    print(num)\n",
        },
        "quiz": [
            {
                "question": "What's the key difference between yield and return inside a function?",
                "options": [
                    "They behave identically",
                    "yield produces a value and pauses, allowing the function to resume later; return exits the function entirely",
                    "return can only be used once per function, yield can be used many times",
                    "yield is only valid inside a class",
                ],
                "correct_index": 1,
                "explanation": "yield pauses the function and hands back a value, but keeps its state so it can continue from that exact point next time. return ends the function's execution completely.",
            },
            {
                "question": "What's a key advantage of a generator over building a full list upfront?",
                "options": [
                    "Generators always produce results faster",
                    "Generators compute each value lazily, which can save memory for large sequences",
                    "Generators can hold more data types than lists",
                    "Generators are always easier to read",
                ],
                "correct_index": 1,
                "explanation": "Because a generator produces one value at a time on demand rather than building the entire sequence in memory upfront, it's much more memory efficient for large or unbounded sequences.",
            },
        ],
    },
    {
        "order": 22,
        "title": "Decorators",
        "theory_text": (
            "A decorator is a function that wraps another function to add extra "
            "behavior around it, without changing the original function's own code."
        ),
        "explanation_text": (
            "In Python, functions are first-class objects, meaning you can pass them "
            "around, store them in variables, and even define a function that takes "
            "another function as an argument and returns a new one. A decorator is "
            "exactly that: a function that accepts a function, wraps it in another "
            "function that adds some behavior, and returns the wrapped version.\n\n"
            "The @ symbol, shown in the code below, is just a convenient shorthand. "
            "Writing @my_decorator directly above a function definition is equivalent to "
            "defining the function normally and then reassigning its name to "
            "my_decorator(the_function).\n\n"
            "Decorators are commonly used for things that apply across many different "
            "functions, like timing how long a function takes to run, logging when a "
            "function is called, or checking permissions before letting a function "
            "execute. The wrapper function typically accepts *args and **kwargs so it "
            "can work with any function, regardless of what arguments that function "
            "expects."
        ),
        "example_code": (
            "def announce(func):\n"
            "    def wrapper(*args, **kwargs):\n"
            "        print(f\"Calling {func.__name__}\")\n"
            "        return func(*args, **kwargs)\n"
            "    return wrapper\n\n"
            "@announce\n"
            "def add(a, b):\n"
            "    return a + b\n\n"
            "print(add(3, 4))"
        ),
        "practice": {
            "instructions": "Write a decorator called announce that prints \"Calling <function name>\" before running the decorated function, then apply it to a simple function of your choice and call it.",
            "starter_code": "def announce(func):\n    # your code here\n    pass\n\n@announce\ndef greet(name):\n    return f\"Hello, {name}\"\n\nprint(greet(\"James\"))\n",
            "solution_code": "def announce(func):\n    def wrapper(*args, **kwargs):\n        print(f\"Calling {func.__name__}\")\n        return func(*args, **kwargs)\n    return wrapper\n\n@announce\ndef greet(name):\n    return f\"Hello, {name}\"\n\nprint(greet(\"James\"))\n",
        },
        "quiz": [
            {
                "question": "What is @my_decorator above a function definition shorthand for?",
                "options": [
                    "Deleting the function",
                    "Defining the function, then reassigning its name to my_decorator(the_function)",
                    "Running the function twice",
                    "Making the function private",
                ],
                "correct_index": 1,
                "explanation": "The @ syntax is pure syntax sugar. It's equivalent to defining the function and then writing function_name = my_decorator(function_name) afterward.",
            },
            {
                "question": "Why does a decorator's inner wrapper function typically accept *args and **kwargs?",
                "options": [
                    "So it can work with any function, regardless of what arguments that function takes",
                    "Because Python requires it for all nested functions",
                    "To make the function run faster",
                    "So the decorator can only be used once",
                ],
                "correct_index": 0,
                "explanation": "Using *args and **kwargs lets the wrapper pass along whatever arguments were given, so the same decorator can be reused on functions with completely different signatures.",
            },
        ],
    },
    {
        "order": 23,
        "title": "Context Managers",
        "theory_text": (
            "The with statement ensures setup and cleanup code runs automatically "
            "around a block, even if an error occurs inside it."
        ),
        "explanation_text": (
            "You've already seen with open(filename) as f used for files, which "
            "guarantees the file gets closed afterward. This pattern, called a context "
            "manager, isn't limited to files. It's a general tool for anything that needs "
            "a reliable setup step and a reliable cleanup step, like opening a network "
            "connection or acquiring a lock.\n\n"
            "You can build your own context manager by defining a class with two special "
            "methods: __enter__, which runs when the with block starts and whose return "
            "value becomes whatever you named after as, and __exit__, which runs when "
            "the block ends, whether it finished normally or an exception was raised "
            "inside it.\n\n"
            "Python's contextlib module offers a shortcut too, letting you write a "
            "generator function instead of a full class, using a single yield to mark the "
            "point where the with block's code actually runs, with setup before it and "
            "cleanup after."
        ),
        "example_code": (
            "class Timer:\n"
            "    def __enter__(self):\n"
            "        print(\"Starting\")\n"
            "        return self\n\n"
            "    def __exit__(self, exc_type, exc_value, traceback):\n"
            "        print(\"Finished\")\n\n"
            "with Timer():\n"
            "    print(\"Doing work\")"
        ),
        "practice": {
            "instructions": "Using contextlib.contextmanager, write a context manager called announce_block that prints \"Entering block\" before the block runs and \"Exiting block\" after it finishes.",
            "starter_code": "from contextlib import contextmanager\n\n@contextmanager\ndef announce_block():\n    # your code here\n    pass\n\nwith announce_block():\n    print(\"Doing some work\")\n",
            "solution_code": "from contextlib import contextmanager\n\n@contextmanager\ndef announce_block():\n    print(\"Entering block\")\n    yield\n    print(\"Exiting block\")\n\nwith announce_block():\n    print(\"Doing some work\")\n",
        },
        "quiz": [
            {
                "question": "What does __exit__ guarantee in a custom context manager?",
                "options": [
                    "It only runs if the block completes without an error",
                    "It runs when the with block ends, whether it finished normally or raised an exception",
                    "It runs before __enter__",
                    "It prevents any exceptions from occurring inside the block",
                ],
                "correct_index": 1,
                "explanation": "__exit__ is guaranteed to run once the with block is done, regardless of whether it completed normally or an exception interrupted it, which is what makes context managers reliable for cleanup.",
            },
            {
                "question": "In a contextlib.contextmanager generator function, what does the yield statement mark?",
                "options": [
                    "The end of the function",
                    "The point where the with block's own code runs, between setup before it and cleanup after",
                    "An error that should be raised",
                    "A value that gets printed automatically",
                ],
                "correct_index": 1,
                "explanation": "Code before yield acts as the setup (like __enter__), and code after yield acts as the cleanup (like __exit__), with the with block's content running at the yield point itself.",
            },
        ],
    },
    {
        "order": 24,
        "title": "Regular Expressions",
        "theory_text": (
            "Regular expressions describe patterns in text, and Python's re module uses "
            "them to search, match, and replace strings based on those patterns."
        ),
        "explanation_text": (
            "Some text problems are hard to solve with plain string methods alone, like "
            "checking whether a string looks like a valid email address, or pulling every "
            "phone number out of a block of text. Regular expressions describe the shape "
            "of what you're looking for using a compact pattern syntax, rather than "
            "spelling out every possible exact match.\n\n"
            "A few building blocks come up constantly: \\d matches any digit, \\w matches "
            "any word character (letters, digits, or underscore), + means \"one or more\" "
            "of whatever came before it, and * means \"zero or more\". re.findall() "
            "returns every non-overlapping match of a pattern in a string as a list, which "
            "is one of the most commonly used functions in the module, shown below.\n\n"
            "re.sub() lets you find a pattern and replace every match with something "
            "else, which is useful for cleaning up or reformatting text in bulk, far "
            "beyond what a simple .replace() call could handle, since .replace() only "
            "matches exact text, not a pattern."
        ),
        "example_code": (
            "import re\n\n"
            "text = \"Order 12 has 3 items, order 45 has 7\"\n"
            "numbers = re.findall(r\"\\d+\", text)\n"
            "print(numbers)"
        ),
        "practice": {
            "instructions": "Write a function looks_like_email(text) that uses the re module to return True if the string contains an @ symbol followed somewhere later by a dot, and False otherwise.",
            "starter_code": "import re\n\ndef looks_like_email(text):\n    # your code here\n    pass\n\nprint(looks_like_email(\"john@example.com\"))\nprint(looks_like_email(\"not an email\"))\n",
            "solution_code": "import re\n\ndef looks_like_email(text):\n    return bool(re.search(r\"@.*\\.\", text))\n\nprint(looks_like_email(\"john@example.com\"))\nprint(looks_like_email(\"not an email\"))\n",
        },
        "quiz": [
            {
                "question": "What does re.findall(r\"\\d+\", text) return?",
                "options": [
                    "The first digit found in text",
                    "A list of every run of one or more consecutive digits found in text",
                    "True or False, depending on whether text contains digits",
                    "The total count of digits in text",
                ],
                "correct_index": 1,
                "explanation": "\\d+ matches one or more consecutive digits, and findall() returns every such match in the string as a list.",
            },
            {
                "question": "How does re.sub() differ from a string's .replace() method?",
                "options": [
                    "They do exactly the same thing",
                    "re.sub() can match and replace based on a pattern, not just exact text",
                    "re.sub() only works on numbers",
                    ".replace() is more powerful than re.sub()",
                ],
                "correct_index": 1,
                "explanation": ".replace() only swaps out exact, literal text. re.sub() can match a whole pattern, like any sequence of digits, and replace every instance of that pattern.",
            },
        ],
    },
    {
        "order": 25,
        "title": "Type Hints & the typing Module",
        "theory_text": (
            "Type hints let you annotate the expected types of variables and function "
            "signatures, improving readability, though Python doesn't enforce them at "
            "runtime."
        ),
        "explanation_text": (
            "As a project grows, it becomes harder to remember or guess what type of "
            "value a function expects or returns just by reading its name. Type hints let "
            "you write that expectation directly into the function signature, as shown "
            "below, making the code easier for both humans and tools to understand.\n\n"
            "It's important to understand that Python itself does not enforce these "
            "hints at runtime. You could still pass the wrong type and Python would try "
            "to run the code anyway, possibly failing later in a confusing way. The real "
            "value comes from static type checking tools, like mypy, which scan your code "
            "ahead of time and flag mismatches before you ever run the program.\n\n"
            "The typing module provides additional building blocks for more complex "
            "hints, like Optional[int] to indicate a value might be an int or might be "
            "None, or List[str] to indicate a list containing only strings. These make "
            "function signatures far more informative than just looking at the "
            "parameter names alone."
        ),
        "example_code": (
            "from typing import Optional\n\n"
            "def find_user(user_id: int) -> Optional[str]:\n"
            "    users = {1: \"John\", 2: \"Emma\"}\n"
            "    return users.get(user_id)\n\n"
            "print(find_user(1))\n"
            "print(find_user(99))"
        ),
        "practice": {
            "instructions": "Add type hints to a function sum_list(numbers) that takes a list of integers and returns their sum as an integer.",
            "starter_code": "def sum_list(numbers):\n    # add type hints to the signature, then implement\n    pass\n\nprint(sum_list([1, 2, 3, 4]))\n",
            "solution_code": "from typing import List\n\ndef sum_list(numbers: List[int]) -> int:\n    return sum(numbers)\n\nprint(sum_list([1, 2, 3, 4]))\n",
        },
        "quiz": [
            {
                "question": "If a function is annotated as def f(x: int) -> str, and you call it with a float instead of an int, what happens when you actually run the program?",
                "options": [
                    "Python raises a TypeError immediately",
                    "Python runs it anyway, since type hints aren't enforced at runtime",
                    "The float is automatically converted to an int",
                    "The program refuses to start",
                ],
                "correct_index": 1,
                "explanation": "Type hints are purely informational as far as the Python interpreter is concerned. Catching a mismatch requires a separate static type checking tool like mypy.",
            },
            {
                "question": "What does Optional[int] indicate about a value?",
                "options": [
                    "It must always be an int",
                    "It can be either an int or None",
                    "It can be any type at all",
                    "It must be a positive integer",
                ],
                "correct_index": 1,
                "explanation": "Optional[int] is shorthand for a value that is either an int or None, commonly used for things like a lookup that might not find anything.",
            },
        ],
    },
    {
        "order": 26,
        "title": "Unit Testing (pytest/unittest)",
        "theory_text": (
            "Automated tests verify that code behaves as expected, letting you catch "
            "regressions quickly whenever the code changes later."
        ),
        "explanation_text": (
            "As a project grows, manually re-checking that everything still works after "
            "every change becomes impractical. Automated tests solve this by writing code "
            "that checks your code, which you can rerun in seconds any time you make a "
            "change.\n\n"
            "pytest, one of the most widely used testing tools in Python, has a simple "
            "convention: any function whose name starts with test_ in a file pytest scans "
            "is treated as a test. Inside that function, assert checks that a condition "
            "is true, and if it isn't, the test fails and pytest reports exactly which "
            "assertion didn't hold.\n\n"
            "Good tests don't just check the obvious, expected case. They also cover edge "
            "cases, like an empty input, a negative number, or a value right at a "
            "boundary, since those are often exactly where bugs hide. Writing a test for "
            "both the normal case and at least one edge case is a habit worth building "
            "early."
        ),
        "example_code": (
            "def add(a, b):\n"
            "    return a + b\n\n"
            "def test_add():\n"
            "    assert add(2, 3) == 5\n"
            "    assert add(-1, 1) == 0"
        ),
        "practice": {
            "instructions": "Write a pytest-style test function test_is_palindrome() that checks the is_palindrome function from an earlier topic against both a normal case (\"Racecar\") and an edge case (an empty string, which should count as a palindrome).",
            "starter_code": "def is_palindrome(s):\n    cleaned = s.lower()\n    return cleaned == cleaned[::-1]\n\ndef test_is_palindrome():\n    # your assertions here\n    pass\n\ntest_is_palindrome()\nprint(\"All tests passed\")\n",
            "solution_code": "def is_palindrome(s):\n    cleaned = s.lower()\n    return cleaned == cleaned[::-1]\n\ndef test_is_palindrome():\n    assert is_palindrome(\"Racecar\") == True\n    assert is_palindrome(\"\") == True\n    assert is_palindrome(\"hello\") == False\n\ntest_is_palindrome()\nprint(\"All tests passed\")\n",
        },
        "quiz": [
            {
                "question": "Why does pytest look for functions named starting with test_?",
                "options": [
                    "It's just a style preference with no real effect",
                    "That naming convention is how pytest automatically discovers which functions are tests to run",
                    "Functions not named that way can't contain assert statements",
                    "It's required by the Python language itself",
                ],
                "correct_index": 1,
                "explanation": "pytest scans files for functions matching that naming pattern and treats them as tests to execute automatically, which is why the convention matters.",
            },
            {
                "question": "Why is it important to test edge cases, not just the typical expected input?",
                "options": [
                    "Edge cases are where bugs often hide, even when the typical case works fine",
                    "Edge cases run faster than normal tests",
                    "pytest requires at least one edge case per function",
                    "Testing edge cases isn't actually necessary",
                ],
                "correct_index": 0,
                "explanation": "A function can easily handle the typical case correctly while still failing on boundaries like empty input or unusual values, which is exactly why dedicated edge case tests matter.",
            },
        ],
    },
    {
        "order": 27,
        "title": "Working with APIs (requests)",
        "theory_text": (
            "The requests library lets a Python program make HTTP requests, so it can "
            "retrieve or send data to web services over the internet."
        ),
        "explanation_text": (
            "A huge amount of real-world Python work involves talking to other services "
            "over the web, whether that's pulling weather data, hitting a company's "
            "internal API, or integrating with a third-party platform. The requests "
            "library makes this straightforward, wrapping the details of HTTP into a few "
            "simple function calls.\n\n"
            "requests.get(url) sends a GET request and returns a response object. That "
            "response has a .status_code attribute, where 200 means success, and other "
            "codes signal various kinds of failure, like 404 for \"not found\". Most APIs "
            "return data as JSON, and the response object's .json() method parses that "
            "directly into a Python dictionary or list, ready to work with.\n\n"
            "It's good practice to check the status code before trusting the response, "
            "since calling .json() on a failed request's response can either raise an "
            "error or return something unexpected, depending on what the server actually "
            "sent back instead of real data."
        ),
        "example_code": (
            "import requests\n\n"
            "response = requests.get(\"https://api.github.com\")\n"
            "print(response.status_code)\n"
            "data = response.json()\n"
            "print(list(data.keys())[:3])"
        ),
        "practice": {
            "instructions": "Write a function fetch_json(url) that makes a GET request to the given URL, and returns the parsed JSON if the status code is 200, or None otherwise.",
            "starter_code": "import requests\n\ndef fetch_json(url):\n    # your code here\n    pass\n\nresult = fetch_json(\"https://api.github.com\")\nprint(result is not None)\n",
            "solution_code": "import requests\n\ndef fetch_json(url):\n    response = requests.get(url)\n    if response.status_code == 200:\n        return response.json()\n    return None\n\nresult = fetch_json(\"https://api.github.com\")\nprint(result is not None)\n",
        },
        "quiz": [
            {
                "question": "What does a status code of 200 indicate?",
                "options": ["The request failed", "The request succeeded", "The server is offline", "The data is still loading"],
                "correct_index": 1,
                "explanation": "200 is the standard HTTP status code for a successful request. Other codes, like 404, signal different kinds of failure.",
            },
            {
                "question": "What does response.json() do?",
                "options": [
                    "Sends a new request",
                    "Parses the response body as JSON into a Python dictionary or list",
                    "Converts the response into plain text only",
                    "Checks whether the request succeeded",
                ],
                "correct_index": 1,
                "explanation": ".json() parses a JSON-formatted response body directly into native Python data structures, which is far more convenient than manually parsing text.",
            },
        ],
    },
    {
        "order": 20,
        "title": "Virtual Environments & Packaging",
        "theory_text": (
            "A virtual environment isolates a project's dependencies from other "
            "projects and from the system-wide Python installation."
        ),
        "explanation_text": (
            "Different projects often need different versions of the same library, and "
            "installing everything globally onto one Python installation quickly leads to "
            "conflicts, where upgrading a package for one project accidentally breaks "
            "another. A virtual environment solves this by giving each project its own "
            "isolated set of installed packages.\n\n"
            "Python's built-in venv module creates one with a single command. Once "
            "created, you activate it, which changes your terminal session so that pip "
            "install and python commands use that isolated environment instead of the "
            "system-wide one. Any packages installed while it's active stay contained to "
            "that project.\n\n"
            "A requirements.txt file records exactly which packages, and which versions, "
            "a project depends on. Running pip freeze while the environment is active "
            "prints out the currently installed packages in a format that can be saved "
            "directly into that file, letting anyone else recreate the exact same "
            "environment with a single pip install command."
        ),
        "example_code": (
            "# From a terminal, not inside Python itself:\n"
            "# python -m venv venv\n"
            "# source venv/bin/activate\n"
            "# pip install requests\n"
            "# pip freeze > requirements.txt"
        ),
        "practice": {
            "instructions": "Write a function parse_requirements(text) that takes the contents of a requirements.txt file as a string (lines like 'requests==2.31.0') and returns a dictionary mapping each package name to its version.",
            "starter_code": "def parse_requirements(text):\n    # your code here\n    pass\n\nsample = \"requests==2.31.0\\nfastapi==0.110.0\"\nprint(parse_requirements(sample))\n",
            "solution_code": "def parse_requirements(text):\n    result = {}\n    for line in text.strip().split(\"\\n\"):\n        name, version = line.split(\"==\")\n        result[name] = version\n    return result\n\nsample = \"requests==2.31.0\\nfastapi==0.110.0\"\nprint(parse_requirements(sample))\n",
        },
        "quiz": [
            {
                "question": "What's the main purpose of a virtual environment?",
                "options": [
                    "To make Python code run faster",
                    "To isolate a project's dependencies from other projects and the system Python installation",
                    "To automatically write your code for you",
                    "To connect to the internet",
                ],
                "correct_index": 1,
                "explanation": "A virtual environment keeps each project's installed packages separate, avoiding version conflicts between projects that need different versions of the same library.",
            },
            {
                "question": "What is requirements.txt typically used for?",
                "options": [
                    "Storing a project's source code",
                    "Recording exactly which packages and versions a project depends on, so others can recreate the same setup",
                    "Replacing the need for a virtual environment",
                    "Running automated tests",
                ],
                "correct_index": 1,
                "explanation": "requirements.txt lists a project's dependencies and their versions, letting anyone else install the exact same set with a single command.",
            },
        ],
    },
]


def seed():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        python_track = Track(
            slug="python",
            name="Python",
            description="Python from the ground up, core syntax through the features you need for real projects.",
        )
        db.add(python_track)
        db.flush()

        for t in TOPICS_DATA:
            topic = Topic(
                track_id=python_track.id,
                order=t["order"],
                title=t["title"],
                theory_text=t["theory_text"],
                explanation_text=t["explanation_text"],
                example_code=t.get("example_code"),
            )
            db.add(topic)
            db.flush()

            snippet = PracticeSnippet(
                topic_id=topic.id,
                instructions=t["practice"]["instructions"],
                starter_code=t["practice"]["starter_code"],
                solution_code=t["practice"]["solution_code"],
            )
            db.add(snippet)

            for q in t["quiz"]:
                db.add(QuizQuestion(
                    topic_id=topic.id,
                    question=q["question"],
                    options_json=json.dumps(q["options"]),
                    correct_index=q["correct_index"],
                    explanation=q["explanation"],
                ))

        db.commit()
        print(f"Seeded track '{python_track.name}' with {len(TOPICS_DATA)} topics.")

        ai_track = Track(
            slug="ai",
            name="Artificial Intelligence",
            description="The foundations of artificial intelligence: what it is, how it got here, and how it's actually used.",
        )
        db.add(ai_track)
        db.flush()

        for t in AI_TOPICS_DATA:
            topic = Topic(
                track_id=ai_track.id,
                order=t["order"],
                title=t["title"],
                theory_text=t["theory_text"],
                explanation_text=t["explanation_text"],
                example_code=t.get("example_code"),
                diagram_svg=t.get("diagram_svg"),
            )
            db.add(topic)
            db.flush()

            if t.get("practice"):
                db.add(PracticeSnippet(
                    topic_id=topic.id,
                    instructions=t["practice"]["instructions"],
                    starter_code=t["practice"]["starter_code"],
                    solution_code=t["practice"]["solution_code"],
                ))

            for q in t["quiz"]:
                db.add(QuizQuestion(
                    topic_id=topic.id,
                    question=q["question"],
                    options_json=json.dumps(q["options"]),
                    correct_index=q["correct_index"],
                    explanation=q["explanation"],
                ))

        db.commit()
        print(f"Seeded track '{ai_track.name}' with {len(AI_TOPICS_DATA)} topics.")

        ml_track = Track(
            slug="ml",
            name="Machine Learning",
            description="How machines learn from data: core concepts, the training workflow, common algorithms, and how to evaluate a model.",
        )
        db.add(ml_track)
        db.flush()

        for t in ML_TOPICS_DATA:
            topic = Topic(
                track_id=ml_track.id,
                order=t["order"],
                title=t["title"],
                theory_text=t["theory_text"],
                explanation_text=t["explanation_text"],
                example_code=t.get("example_code"),
                diagram_svg=t.get("diagram_svg"),
            )
            db.add(topic)
            db.flush()

            if t.get("practice"):
                db.add(PracticeSnippet(
                    topic_id=topic.id,
                    instructions=t["practice"]["instructions"],
                    starter_code=t["practice"]["starter_code"],
                    solution_code=t["practice"]["solution_code"],
                ))

            for q in t["quiz"]:
                db.add(QuizQuestion(
                    topic_id=topic.id,
                    question=q["question"],
                    options_json=json.dumps(q["options"]),
                    correct_index=q["correct_index"],
                    explanation=q["explanation"],
                ))

        db.commit()
        print(f"Seeded track '{ml_track.name}' with {len(ML_TOPICS_DATA)} topics.")

        dl_track = Track(
            slug="dl",
            name="Deep Learning",
            description="Neural networks from the ground up: neurons, training, and the architectures (CNNs, RNNs, Transformers) behind modern AI.",
        )
        db.add(dl_track)
        db.flush()

        for t in DL_TOPICS_DATA:
            topic = Topic(
                track_id=dl_track.id,
                order=t["order"],
                title=t["title"],
                theory_text=t["theory_text"],
                explanation_text=t["explanation_text"],
                example_code=t.get("example_code"),
                diagram_svg=t.get("diagram_svg"),
            )
            db.add(topic)
            db.flush()

            if t.get("practice"):
                db.add(PracticeSnippet(
                    topic_id=topic.id,
                    instructions=t["practice"]["instructions"],
                    starter_code=t["practice"]["starter_code"],
                    solution_code=t["practice"]["solution_code"],
                ))

            for q in t["quiz"]:
                db.add(QuizQuestion(
                    topic_id=topic.id,
                    question=q["question"],
                    options_json=json.dumps(q["options"]),
                    correct_index=q["correct_index"],
                    explanation=q["explanation"],
                ))

        db.commit()
        print(f"Seeded track '{dl_track.name}' with {len(DL_TOPICS_DATA)} topics.")

        prompt_track = Track(
            slug="prompt-engineering",
            name="Prompt Engineering & LLM APIs",
            description="The fundamentals of working with large language models directly: message roles, sampling parameters, prompting techniques, structured output, function calling, and streaming.",
        )
        db.add(prompt_track)
        db.flush()

        for t in PROMPT_ENGINEERING_TOPICS_DATA:
            topic = Topic(
                track_id=prompt_track.id,
                order=t["order"],
                title=t["title"],
                theory_text=t["theory_text"],
                explanation_text=t["explanation_text"],
                example_code=t.get("example_code"),
                diagram_svg=t.get("diagram_svg"),
            )
            db.add(topic)
            db.flush()

            if t.get("practice"):
                db.add(PracticeSnippet(
                    topic_id=topic.id,
                    instructions=t["practice"]["instructions"],
                    starter_code=t["practice"]["starter_code"],
                    solution_code=t["practice"]["solution_code"],
                ))

            for q in t["quiz"]:
                db.add(QuizQuestion(
                    topic_id=topic.id,
                    question=q["question"],
                    options_json=json.dumps(q["options"]),
                    correct_index=q["correct_index"],
                    explanation=q["explanation"],
                ))

        db.commit()
        print(f"Seeded track '{prompt_track.name}' with {len(PROMPT_ENGINEERING_TOPICS_DATA)} topics.")

        genai_track = Track(
            slug="genai",
            name="Generative AI",
            description="Building with large language models: prompts and chains, embeddings and vector databases, RAG pipelines, and agentic workflows with LangGraph.",
        )
        db.add(genai_track)
        db.flush()

        for t in GENAI_TOPICS_DATA:
            topic = Topic(
                track_id=genai_track.id,
                order=t["order"],
                title=t["title"],
                theory_text=t["theory_text"],
                explanation_text=t["explanation_text"],
                example_code=t.get("example_code"),
                diagram_svg=t.get("diagram_svg"),
            )
            db.add(topic)
            db.flush()

            if t.get("practice"):
                db.add(PracticeSnippet(
                    topic_id=topic.id,
                    instructions=t["practice"]["instructions"],
                    starter_code=t["practice"]["starter_code"],
                    solution_code=t["practice"]["solution_code"],
                ))

            for q in t["quiz"]:
                db.add(QuizQuestion(
                    topic_id=topic.id,
                    question=q["question"],
                    options_json=json.dumps(q["options"]),
                    correct_index=q["correct_index"],
                    explanation=q["explanation"],
                ))

        db.commit()
        print(f"Seeded track '{genai_track.name}' with {len(GENAI_TOPICS_DATA)} topics.")

        frameworks_track = Track(
            slug="frameworks",
            name="Python Frameworks",
            description="The hands-on libraries and frameworks an AI/ML engineer actually uses: data tools, scikit-learn, APIs, and GenAI tooling like LangChain and LangGraph.",
        )
        db.add(frameworks_track)
        db.flush()

        for t in FRAMEWORKS_TOPICS_DATA:
            topic = Topic(
                track_id=frameworks_track.id,
                order=t["order"],
                title=t["title"],
                theory_text=t["theory_text"],
                explanation_text=t["explanation_text"],
                example_code=t.get("example_code"),
                diagram_svg=t.get("diagram_svg"),
            )
            db.add(topic)
            db.flush()

            if t.get("practice"):
                db.add(PracticeSnippet(
                    topic_id=topic.id,
                    instructions=t["practice"]["instructions"],
                    starter_code=t["practice"]["starter_code"],
                    solution_code=t["practice"]["solution_code"],
                ))

            for q in t["quiz"]:
                db.add(QuizQuestion(
                    topic_id=topic.id,
                    question=q["question"],
                    options_json=json.dumps(q["options"]),
                    correct_index=q["correct_index"],
                    explanation=q["explanation"],
                ))

        db.commit()
        print(f"Seeded track '{frameworks_track.name}' with {len(FRAMEWORKS_TOPICS_DATA)} topics.")

        sql_track = Track(
            slug="sql",
            name="SQL",
            description="Querying and managing relational data: SELECT and filtering, joins, aggregation, subqueries, indexes, and using SQL for ML feature engineering.",
        )
        db.add(sql_track)
        db.flush()

        for t in SQL_TOPICS_DATA:
            topic = Topic(
                track_id=sql_track.id,
                order=t["order"],
                title=t["title"],
                theory_text=t["theory_text"],
                explanation_text=t["explanation_text"],
                example_code=t.get("example_code"),
                diagram_svg=t.get("diagram_svg"),
            )
            db.add(topic)
            db.flush()

            if t.get("practice"):
                db.add(PracticeSnippet(
                    topic_id=topic.id,
                    instructions=t["practice"]["instructions"],
                    starter_code=t["practice"]["starter_code"],
                    solution_code=t["practice"]["solution_code"],
                ))

            for q in t["quiz"]:
                db.add(QuizQuestion(
                    topic_id=topic.id,
                    question=q["question"],
                    options_json=json.dumps(q["options"]),
                    correct_index=q["correct_index"],
                    explanation=q["explanation"],
                ))

        db.commit()
        print(f"Seeded track '{sql_track.name}' with {len(SQL_TOPICS_DATA)} topics.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
