class Stack:
    def __init__(self) -> None:
        self.items = []

    def push(self, value: int) -> None:
        self.items.append(value)

    def pop(self) -> int:
        if self.is_empty():
            return None
        return self.items.pop()

    def is_empty(self) -> bool:
        return len(self.items) == 0


