#Task 1
def hello():
    return "Hello!"

#Task 2
def greet(name):
    return f"Hello, {name}!"

#Task 3
def calc(a, b, operation="multiply"):
    try:
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            return a / b
        elif operation == "modulo":
            return a % b
        elif operation == "int_divide":
            return a // b
        elif operation == "power":
            return a ** b
        else:
            return "Unknown operation"
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"
#print(calc(10, 15, "subtract"))

#Task 4
def data_type_conversion(value, data_type):
    try:
        if data_type == "int":
            return int(value)
        elif data_type == "float":
            return float(value)
        elif data_type == "str":
            return str(value)
        else:
            return "Unknown data type"
    except (ValueError, TypeError):
        return f"You can't convert {value} into a {data_type}."

#print (data_type_conversion(value=10, data_type="float"))

#Task 5
def grade(*args):
    try:
        #to calculate the average
        average = sum(args) / len(args)

        #to determine gthe letter grade
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"
    except (TypeError, ZeroDivisionError):
        return "Invalid data was provided."
    
#print(grade(80, 70, 99))

#Task 6
def repeat(string, count):
    result = ""
    for i in range(count):
        result += string
    return result
    
#print(repeat("Hello", 5))

#Task 7
def student_scores(mode, **kwargs):
    try:
        if mode == "best":
            best_student = max(kwargs, key=kwargs.get)
            return best_student
        elif mode == "mean":
            total = sum (kwargs.values())
            count = len(kwargs)
            return total / count
        else:
            return "Invalid mode"
    except (ValueError, TypeError, ZeroDivisionError):
        return "Invalid data"

#print(student_scores("best", Alice=90, Bob=79, Cat=99))
#print(student_scores("mean", Alice=90, Bob=79, Cat=99))

#Task 8
def titleize(text):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]

    words = text.split()

    if not words:
        return ""
    
    #loop through words
    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1:
            words[i] = word.capitalize()

        elif word.lower() not in little_words:
            words[i] = word.capitalize()

        else:
            words[i] = word.lower()

    return " ".join(words)

#print(titleize("hello from outerspace: a biography"))
   
#Task 9
def hangman(secret, guess):
    result = ""
    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"
    return result
#print(hangman("snoopy", "oy"))    

#Task 10
def pig_latin(text):
    vowels = "aeiou"
    words = text.split()
    result_words = []

    for word in words:
        if word[0] in vowels:
            pig_word = word + "ay"
        else:
            i = 0
            while i < len(word):
                if i + 1 < len(word) and word[i:i+2] == "qu":
                    i += 2
                    break
                elif word[i] in vowels:
                    break
                else:
                    i += 1
            pig_word = word[i:] + word[:i] + "ay"
        result_words.append(pig_word)

    return " ".join(result_words)

#print(pig_latin("apple"))
#print(pig_latin("square"))

