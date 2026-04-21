def hello():
    return "Hello!"

result = hello()  

def greet(name):
    return("Hello, " + name + "!")

def calc(a, b, operation="multiply"):
    try:
        match operation:
            case "add":
                return a + b
            case "subtract":
                return a - b
            case "multiply":
                return a * b
            case "divide":
                return a / b
            case "modulo":
                return a % b
            case "int_divide":
                return a // b
            case "power":
                return a ** b
    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"

def data_type_conversion(value, data_type):
    try:
        match data_type:
            case "float":
                return float(value)
            case "str":
                return str(value)
            case "int":
                return int(value)
    except (ValueError, TypeError):
        return f"You can't convert {value} into a {data_type}."
    
def grade(*args):
    try:
        average = sum(args) / len(args)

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
    
def repeat(text, count):
    result = ""
    for _ in range(count):
        result += text
    return result   

def student_scores(option, **kwargs):
    if option == "best":
        return max(kwargs, key=kwargs.get)
    elif option == "mean":
        return sum(kwargs.values()) / len(kwargs)
    
def titleize(text):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    words = text.split()
    result_words = []

    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1:
            result_words.append(word.capitalize())
        elif word in little_words:
            result_words.append(word)
        else:
            result_words.append(word.capitalize())

    return " ".join(result_words)

def hangman(secret, guess):
    result = ""
    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"
    return result

def pig_latin(sentence):
    vowels = "aeiou"
    words = sentence.split()
    result_words = []

    for word in words:
        if word[0] in vowels:
            pig_word = word + "ay"
        else:
            i = 0
            while i < len(word) and word[i] not in vowels:
                if word[i] == "q" and i + 1 < len(word) and word[i + 1] == "u":
                    i += 2
                else:
                    i += 1
            pig_word = word[i:] + word[:i] + "ay"

        result_words.append(pig_word)

    return " ".join(result_words)