while True:
    print("Type 2 numbers:")
    num1 = float(input("Number 1:"))
    num2 = float(input("Number 2:"))
    operations = input("Choose (+, -, *, /, %, <, >):")
    
    if operations == "+":
        answer = num1 + num2
        print("result:", num1, "+", num2, "=", answer)
    elif operations == "-":
        answer = num1 - num2
        print("result:", num1, "-", num2, "=", answer)
    elif operations == "*":
        answer = num1 * num2
        print("result:", num1, "*", num2, "=", answer)
    elif operations == "/":
        answer = num1 / num2
        print("result:", num1, "/", num2, "=", answer)
    elif operations == "%":
        answer = num1 % num2
        print("result:", num1, "%", num2, "=", answer)
    elif operations == "<":
        answer = num1 < num2
        print("result:", num1, "<", num2, "=", answer)
    elif operations == ">":
        answer = num1 > num2
        print("result:", num1, ">", num2, "=", answer)
    else:
        print("Invalid Operation")

    answer2 = input("Do another calculation? (y/n): ")
    if answer2 == "n":
        break