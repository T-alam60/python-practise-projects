questions = [
    ["Who is Shah Rukh Khan?", "Cricketer", "Actor", "Doctor", "Singer", 1],
    ["Capital of India?", "Mumbai", "Delhi", "Kolkata", "Chennai", 1],
    ["Which language is used for web development?", "Python", "HTML", "C", "Java", 1],
    ["Who is the Prime Minister of India?", "Rahul Gandhi", "Narendra Modi", "Amit Shah", "Yogi Adityanath", 1],
    ["2 + 2 = ?", "3", "4", "5", "6", 1],
    ["Which is a programming language?", "Python", "Snake", "Lion", "Tiger", 0],
    ["Largest planet in solar system?", "Earth", "Mars", "Jupiter", "Venus", 2],
    ["Which company owns Android?", "Apple", "Microsoft", "Google", "Amazon", 2],
    ["Who invented Python?", "Dennis Ritchie", "James Gosling", "Guido van Rossum", "Elon Musk", 2],
    ["RAM stands for?", "Read Access Memory", "Random Access Memory", "Run Access Memory", "Rapid Access Memory", 1],
    ["Which is an operating system?", "Windows", "Python", "HTML", "Chrome", 0],
    ["Fastest animal on land?", "Dog", "Lion", "Cheetah", "Horse", 2],
    ["Which symbol is used for comments in Python?", "//", "#", "/* */", "--", 1],
    ["How many continents are there?", "5", "6", "7", "8", 2],
    ["Which keyword is used to define a function in Python?", "func", "function", "def", "define", 2]
]

score = 0

print(" Welcome to the Python Quiz ")

for question in questions:
    print("\n" + question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")

    ans = input("Enter your answer (a/b/c/d): ").lower()

    options = {
        "a": 0,
        "b": 1,
        "c": 2,
        "d": 3
    }

    if ans in options:
        if question[5] == options[ans]:
            print(" Correct Answer")
            score += 1
        else:
            print(" Wrong Answer")
            print("Better luck next time!")
            break
    else:
        print(" Invalid choice")
        break

print(f"\n Your Final Score: {score}/{len(questions)}")
