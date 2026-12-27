print("----------WELCOME TO QUIZ GAME----------")
quiz = [
    {
        "question": "What does the self keyword represent in Python?",
        "options": {"A": "The class", "B": "The current object (instance)", "C": "A variable", "D": "The parent class"},
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": {"A": "func", "B": "define", "C": "def", "D": "function"},
        "answer": "C"
    },
    {
        "question": "Which data type stores True or False values?",
        "options": {"A": "int", "B": "bool", "C": "str", "D": "float"},
        "answer": "B"
    },
    {
        "question": "Which loop is used to iterate over a sequence?",
        "options": {"A": "repeat", "B": "for", "C": "switch", "D": "do"},
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": {"A": "//", "B": "#", "C": "/*", "D": "--"},
        "answer": "B"
    },
    {
        "question": "Which function displays output?",
        "options": {"A": "display()", "B": "show()", "C": "print()", "D": "output()"},
        "answer": "C"
    },
    {
        "question": "Which function accepts user input?",
        "options": {"A": "scan()", "B": "input()", "C": "get()", "D": "read()"},
        "answer": "B"
    },
    {
        "question": "Which keyword creates a class?",
        "options": {"A": "Class", "B": "object", "C": "class", "D": "define"},
        "answer": "C"
    },
    {
        "question": "Which operator is used for exponentiation?",
        "options": {"A": "^", "B": "**", "C": "*", "D": "//"},
        "answer": "B"
    },
    {
        "question": "Which collection is mutable?",
        "options": {"A": "tuple", "B": "string", "C": "list", "D": "frozenset"},
        "answer": "C"
    },
    {
        "question": "Which collection stores key-value pairs?",
        "options": {"A": "list", "B": "tuple", "C": "dictionary", "D": "set"},
        "answer": "C"
    },
    {
        "question": "Which function returns the length of a list?",
        "options": {"A": "size()", "B": "count()", "C": "len()", "D": "length()"},
        "answer": "C"
    },
    {
        "question": "Which keyword is used for conditional statements?",
        "options": {"A": "when", "B": "if", "C": "case", "D": "loop"},
        "answer": "B"
    },
    {
        "question": "Which keyword is used with if when all previous conditions are false?",
        "options": {"A": "else", "B": "elif", "C": "default", "D": "otherwise"},
        "answer": "A"
    },
    {
        "question": "Which keyword is used to import a module?",
        "options": {"A": "include", "B": "using", "C": "import", "D": "require"},
        "answer": "C"
    },
    {
        "question": "Which keyword exits a loop?",
        "options": {"A": "continue", "B": "break", "C": "stop", "D": "exit"},
        "answer": "B"
    },
    {
        "question": "Which keyword skips the current iteration?",
        "options": {"A": "continue", "B": "break", "C": "skip", "D": "pass"},
        "answer": "A"
    },
    {
        "question": "Which keyword is used to handle exceptions?",
        "options": {"A": "catch", "B": "try", "C": "error", "D": "handle"},
        "answer": "B"
    },
    {
        "question": "Which block runs if an exception occurs?",
        "options": {"A": "catch", "B": "except", "C": "error", "D": "finally"},
        "answer": "B"
    },
    {
        "question": "Which block always executes after try?",
        "options": {"A": "except", "B": "else", "C": "finally", "D": "end"},
        "answer": "C"
    },
    {
        "question": "Which function opens a file?",
        "options": {"A": "file()", "B": "read()", "C": "open()", "D": "create()"},
        "answer": "C"
    },
    {
        "question": "Which mode opens a file for reading?",
        "options": {"A": "r", "B": "w", "C": "a", "D": "x"},
        "answer": "A"
    },
    {
        "question": "Which mode opens a file for writing?",
        "options": {"A": "r", "B": "w", "C": "a", "D": "rb"},
        "answer": "B"
    },
    {
        "question": "Which mode appends data to a file?",
        "options": {"A": "r", "B": "w", "C": "a", "D": "x"},
        "answer": "C"
    },
    {
        "question": "Which keyword creates an object?",
        "options": {"A": "new", "B": "create", "C": "No keyword is required", "D": "object"},
        "answer": "C"
    },
    {
        "question": "Which function converts a string to an integer?",
        "options": {"A": "str()", "B": "float()", "C": "int()", "D": "list()"},
        "answer": "C"
    },
    {
        "question": "Which function converts a number to a string?",
        "options": {"A": "str()", "B": "int()", "C": "chr()", "D": "ord()"},
        "answer": "A"
    },
    {
        "question": "Which method adds an item to the end of a list?",
        "options": {"A": "insert()", "B": "append()", "C": "extend()", "D": "push()"},
        "answer": "B"
    },
    {
        "question": "Which method removes the last item from a list?",
        "options": {"A": "remove()", "B": "delete()", "C": "pop()", "D": "clear()"},
        "answer": "C"
    },
    {
        "question": "Which collection does not allow duplicate values?",
        "options": {"A": "list", "B": "tuple", "C": "set", "D": "dictionary"},
        "answer": "C"
    },
    {
        "question": "Which keyword defines an anonymous function?",
        "options": {"A": "lambda", "B": "def", "C": "anonymous", "D": "func"},
        "answer": "A"
    },
    {
        "question": "Which keyword is used to inherit a class?",
        "options": {"A": "extends", "B": "inherits", "C": "Use parentheses with the parent class", "D": "super"},
        "answer": "C"
    },
    {
        "question": "Which method is called automatically when an object is created?",
        "options": {"A": "__start__", "B": "__create__", "C": "__init__", "D": "__newobject__"},
        "answer": "C"
    },
    {
        "question": "Which keyword returns a value from a function?",
        "options": {"A": "print", "B": "yield", "C": "return", "D": "pass"},
        "answer": "C"
    },
    {
        "question": "Which operator checks equality?",
        "options": {"A": "=", "B": "==", "C": "!=", "D": ":="},
        "answer": "B"
    },
    {
        "question": "Which operator performs floor division?",
        "options": {"A": "/", "B": "%", "C": "//", "D": "**"},
        "answer": "C"
    },
    {
        "question": "Which function generates a range of numbers?",
        "options": {"A": "range()", "B": "list()", "C": "numbers()", "D": "sequence()"},
        "answer": "A"
    },
    {
        "question": "Which keyword represents no value?",
        "options": {"A": "False", "B": "Null", "C": "None", "D": "Empty"},
        "answer": "C"
    },
    {
        "question": "Which method converts a string to uppercase?",
        "options": {"A": "upper()", "B": "capitalize()", "C": "title()", "D": "casefold()"},
        "answer": "A"
    },
    {
        "question": "Which method converts a string to lowercase?",
        "options": {"A": "lower()", "B": "small()", "C": "down()", "D": "case()"},
        "answer": "A"
    },
    {
        "question": "Which keyword is used to define a generator?",
        "options": {"A": "return", "B": "yield", "C": "generate", "D": "next"},
        "answer": "B"
    },
    {
        "question": "Which built-in function sorts a list and returns a new list?",
        "options": {"A": "sort()", "B": "order()", "C": "sorted()", "D": "arrange()"},
        "answer": "C"
    },
    {
        "question": "Which method sorts a list in place?",
        "options": {"A": "sorted()", "B": "sort()", "C": "order()", "D": "arrange()"},
        "answer": "B"
    },
    {
        "question": "Which keyword creates an empty function or block?",
        "options": {"A": "continue", "B": "pass", "C": "break", "D": "skip"},
        "answer": "B"
    },
    {
        "question": "Which operator checks if a value exists in a collection?",
        "options": {"A": "is", "B": "in", "C": "==", "D": "not"},
        "answer": "B"
    },
    {
        "question": "Which operator checks object identity?",
        "options": {"A": "==", "B": "=", "C": "is", "D": "in"},
        "answer": "C"
    },
    {
        "question": "Which keyword is used to define asynchronous functions?",
        "options": {"A": "async", "B": "await", "C": "thread", "D": "parallel"},
        "answer": "A"
    },
    {
        "question": "Which keyword is used inside an async function to wait for a task?",
        "options": {"A": "pause", "B": "wait", "C": "await", "D": "yield"},
        "answer": "C"
    },
    {
        "question": "Which module is commonly used to generate random numbers?",
        "options": {"A": "math", "B": "random", "C": "os", "D": "time"},
        "answer": "B"
    },
    {
        "question": "Which function returns both the index and value while looping?",
        "options": {"A": "enumerate()", "B": "range()", "C": "zip()", "D": "items()"},
        "answer": "A"
    }
]
score = 0
number_of_questions = 0
def show_question_and_options(question_no):
    print(quiz[question_no]["question"])
    print(f"A : {quiz[question_no]["options"]["A"]}\nB : {quiz[question_no]["options"]["B"]}\nC : {quiz[question_no]["options"]["C"]}\nD : {quiz[question_no]["options"]["D"]}")
    user_input = input("Your Answer :(A/B/C/D) :").capitalize()
    global number_of_questions
    number_of_questions += 1
    if user_input == quiz[question_no]["answer"]:
        print("You are right.")
        global score
        score += 1
        print(f"Score : {score}/{number_of_questions}")
    else:
        print("Oh ! no you are wrong.")
        print(f"Correct answer : {quiz[question_no]["answer"]}")
        print(f"Score : {score}/{number_of_questions}")
    while question_no != 49:
        question_no += 1
        user_choice = input("Proceed to next question:(yes/no) : ").lower()
        if user_choice == 'yes':
            show_question_and_options(question_no)
            return 
        else:
            percentage = (score * 100 )//number_of_questions
            print(f"You are {percentage} % Accurate.")
            if percentage >= 90:
             print("🌟 Outstanding! You have performed exceptionally well. Keep shining!")
            elif percentage >= 80:
             print("🎉 Excellent work! You're doing a fantastic job. Keep it up!")
            elif percentage >= 70:
             print("👍 Very Good! You're on the right track. Keep improving!")
            elif percentage >= 60:
             print("😊 Good effort! A little more practice will take you even higher.")
            elif percentage >= 50:
             print("📚 Fair performance. Stay consistent and you'll see great improvement.")
            elif percentage >= 40:
             print("💪 You passed! Don't stop here—work harder and aim higher next time.")
            else:
             print("🌱 Don't lose hope. Every expert was once a beginner. Learn from your mistakes and come back stronger!")
            break

question_no = 0
show_question_and_options(question_no=question_no)