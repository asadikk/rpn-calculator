
class Queue:
    
    def __init__(self) -> None:
        self.items = []

    def enqueue(self, value: str) -> None:
        self.items.append(value)

    def dequeue(self) -> str:
        if self.size() == 0:
            return None
        return self.items.pop(0)

    def size(self) -> bool:
        return len(self.items)

    def print(self) -> None:
        for item in self.items:
            print(item)
