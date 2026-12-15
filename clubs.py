from pyscript import document


def compute(event):
    val1 = document.querySelector("#num1").value
    val2 = document.querySelector("#num2").value
    op = document.querySelector("#operation").value
    output = document.querySelector("#result")

    if val1 == "" or val2 == "":
        output.innerHTML = "Please enter both numbers."
        return

    num1 = float(val1)
    num2 = float(val2)

    if op == "+":
        ans = num1 + num2
    elif op == "-":
        ans = num1 - num2
    elif op == "*":
        ans = num1 * num2
    elif op == "/":
        if num2 == 0:
            output.innerHTML = "Cannot divide by zero."
            return
        ans = num1 / num2

    output.innerHTML = "<b>Result:</b> " + str(round(ans, 2))
