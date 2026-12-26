from stack import Stack
from queue import Queue


class Calculator:
    
    def __init__(self) -> None:
        self.history = Queue()

    def evaluate(self, expression: str) -> float:
        stack = Stack()

        for token in expression.split():
            if token in ["+", "-", "*", "/"]:
                right = stack.pop()
                left = stack.pop()

                if token == "+":
                    result = left + right
                elif token == "-":
                    result = left - right
                elif token == "*":
                    result = left * right
                else:
                    result = left // right

                stack.push(result)
            else:
                stack.push(int(token))

        result = stack.pop()
        self.history.enqueue(f"{expression} = {result}")
        return result

    def print_history(self) -> None:
        history_size = self.history.size()

        for _ in range(history_size):
            entry = self.history.dequeue()
            print(entry)
            self.history.enqueue(entry)


def main() -> None:
    calculator = Calculator()

    print("Welcome to the Reverse Polish Notation calculator.")
    while True:
        expression = input("Enter an RPN expression, 'history', or 'quit': ")

        if expression == "quit":
            break
        elif expression == "history":
            calculator.print_history()
        else:
            try:
                result = calculator.evaluate(expression)
                print(f"Result: {result}")
            except ValueError as e:
                print("Error:", e)


if __name__ == "__main__":
    main()
