HISTORY_FILE = "./Calculator/history.txt"

def show_history():
  with open(HISTORY_FILE, "r") as file:
    lines = file.readlines()
    if len(lines) == 0:
      print("No history found!")
    else:
      for line in reversed(lines):
        print(line.strip())


def clear_history():
  with open(HISTORY_FILE, "w") as file:
    print("History Cleared")


def save_to_history(equation, result):
  with open(HISTORY_FILE, 'a') as file:
    file.write(f"{equation} = {str(result)} \n")


def calculate(user_input):
  parts =  user_input.split()
  if len(parts) != 3:
    print("Invalid input. use format: number operator number (e.g 8 + 8)")
    return

  num1 = float(parts[0])
  optr = parts[1]
  num2 = float(parts[2])

  if optr == "+":
    result = num1 + num2
  elif optr == "-":
    result = num1 - num2 
  elif optr == "*":
    result = num1 * num2
  elif optr == "/":
    result = num1 / num2
  else:
    print("Invalid Operator. Use only + - * /.")
    return

  if int(result) == result:
    result = int(result) 
  print("Result:", result)

  save_to_history(user_input, result)


def main():
  print("---" * 20)
  print("SIMPLE CALCULATOR (type history, clear or exit)")
  print("---" * 20)

  while True:
    user_input = input("Enter calculation (+ - * /) or command (history, clear or exit) : ")

    if user_input == "exit":
      print("Goodbye!")
      break
    elif user_input == "history":
      show_history()
    elif user_input == "clear":
      clear_history()
    else:
      calculate(user_input)


main()