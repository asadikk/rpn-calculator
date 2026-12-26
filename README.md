# Stacks and Queues

In this lab, we will build a Stack and Queue, then use them to build a [Reverse Polish Notation (RPN)](https://en.wikipedia.org/wiki/Reverse_Polish_notation) calculator with a history.


### Context

The standard way of writing algebraic expressions is called "infix notation" 
(e.g., `3 + 4 * 2 = 11`) and requires us to process operators in a specific order of precedence, known as PEMDAS:
  - Parenthesis
  - Exponents
  - Multiplication and Division (left-to-right)
  - Addition and Subtraction (left-to-right)

If we want to process a lower-precedence operator before (e.g., `3 + 4` 
before `4 * 2`), we need to surround the expression with parentheses, which 
are the highest precedence (`(3 + 4) * 2 = 14`). Reverse Polish Notation 
(aka "postfix" notation) removes the need for parentheses by changing how we 
write the expression. Operators are written in the order in which they are 
evaluated, and placed after their operands. This ordering removes any 
ambiguity about precedence, since there is only ever one way to evaluate the expression, and no parentheses are needed.

Some examples:

| Infix | RPN / Postfix | Evaluation |
| --- | --- | --- |
| `3 + 4` | `3 4 +` | ` 7 ` |
| `(3 + 4) * 2` | `3 4 + 2 *` | `14` |
| `3 + 4 * 2` | `3 4 2 * +` | `11` |
| `10 - 2 * 3 + 1` | `10 2 3 * - 1 +` | `5` |
| `(5 + 3) * (10 - 4)` | `5 3 + 10 4 - *` | `48` |
| `2 * 3 + 4 * 5 - 1` | `2 3 * 4 5 * + 1 -` | `25` |

### The RPN algorithm

RPN expressions are evaluated left-to-right. Read each token in sequence (a 
token is any sequence of non-whitespace characters, so either a number or operator). When an operator is encountered, we evaluate the previous *two* operands, and replace them with the result of the operation. To evaluate an RPN expression, we will use a stack. 

1. Read each token in the input. 
2. If the token is an operand, push it onto the stack. 
3. If the token is an operator, pop the previous two operands from the stack and evaluate the expression. Push the result onto the stack (in other words, the result becomes the next operand).
4. Continue processing the input until you reach the end of the input. The last element on the stack will be the result.


For example, to process the expression `10 2 3 * - 1 +`:
1. Push `10` onto the stack
2. Push `2` onto the stack
3. Push `3` onto the stack
4. Read `*`. This is an operator, so pop `3` and `2` from the stack and multiply them. `2 * 3 = 6`, so push `6` onto the stack.
5. Read `-`. This is an operator, so pop `6` and `10` from the stack and 
   subtract. `10 - 6 = 4`, so push `4` onto the stack.
6. Push `1` onto the stack.
7. Read `+`. This is an operator, so pop `1` and `4` from the stack and add. `1 + 4 = 5`, so push `5` onto the stack.
8. There are no more tokens to read. A valid expression will always leave exactly one element on the stack, so we pop `5` from the stack and return it as the result.

## Part 1: Implement the Stack class

In `stack.py`, complete the methods to implement a Stack. You can use either an array-based stack or a linked-list stack, the choice is up to you. 

### Implement `push()`

Put an element onto the top of the stack. For this assignment, our stack will be unbounded.

### Implement `pop()`

Remove and return the element on the top of the stack. You can choose to return `None` or raise an error if the stack is empty.

If you want to raise an error, you can use code similar to `raise ValueError("Stack is empty")`. Customize the message however you like.

### Implement `is_empty()`

- Return `True` if the stack contains no elements, otherwise return `False`.


## Part 2: Build the RPN calculator

### Implement `evaluate()`

Given a string `expression` containing a valid RPN expression, calculate and return the result.

- Implement the RPN algorithm described above. Split the expression into tokens, and for each token:
  - If it's a number, push it onto a `Stack`.
  - If it's an operator (`+`, `-`, `*`, `/`), pop the top two values from the stack. Apply the operator, using the second value popped as the left operand and the first as the right operand, since operands are pushed in the order they appear.
  - Push the result back onto the stack.
- After processing every token, the stack should contain exactly one value: the result. Return it.
- You can assume that operands are always integers, and you can do integer division. You do not need to handle non-numeric operands (but should handle negative values). Python's `.split()` method is all you need.


### Optional: handling invalid expressions

A well-formed RPN expression should never leave your stack in an unexpected 
state. If it does, the input was invalid, and your code should raise an 
error rather than return an incorrect result. Try to handle the following cases:

- **Too few operands**: if an operator is encountered but the stack has fewer than two values on it, the expression is invalid. 
- **Too many operands**: if, after processing every token, the stack contains more than one value, the expression left leftover operands unused. 
- **Empty stack at the end**: if, after processing every token, the stack is empty, no result was ever computed.

You can use Python's built-in `ValueError` for these cases, with a message describing what went wrong.

## Part 3: Build a Queue

You can use either an array-based queue or a linked-list queue, the choice is up to you. Feel free to reuse your linked list code from previous assignments. 

**Note:** for extra practice, consider building the opposite of however you built your `Stack`. If your stack uses an array, try making your queue a linked list.

### Implement `enqueue()`
Add a value to the end of the queue.

### Implement `dequeue()`
Remove and return the value at the front of the queue. You can choose to 
return `None` or raise an error if the queue is empty.

If you want to raise an error, you can use code similar to `raise ValueError("Queue is empty")`. Customize the message however you like.

### Implement `size()`

Return the number of elements in the queue.


## Part 4: Store calculation history

### Update `evaluate()`

In the `Calculator` class, initialize your history `Queue` in the constructor. Update your `evaluate()` method to save both the expression and its result to the history queue as a string (e.g., `"3 4 + 2 * = 14"`).

### Implement `print_history()`

Show the history of RPN calculations and their result by printing each 
entry in the history queue from oldest to newest.

- Print each element in the order in which it appears in the queue. If you 
  simply `dequeue()` all elements, they will be in the right order.
- Dequeueing every element will leave your queue empty the next time you 
  view the history. This is fine, but we can do better. Repeat $N$ times, where $N$ is the size of the queue: 
  - dequeue an element
  - print it
  - then enqueue it
- You will end up with a queue in the same state as when you started. Why
  does this work?

## Example output

```
$ python calculator.py
Welcome to the Reverse Polish Notation calculator.
Type 'history' to see the history
Type 'quit' to exit the program
Enter an RPN expression: 3 4 +
Result: 7
Enter an RPN expression: 3 4 + 2 *
Result: 14
Enter an RPN expression: history
3 4 + = 7
3 4 + 2 * = 14
Enter an RPN expression: quit
```

## Reflection

- What part of this lab did you find the most challenging?
- How does using the `Stack` interface (push/pop/is_empty) instead of a full-featured `list` change how you think about the data as you write `evaluate()`? Did restricting yourself to those operations ever feel limiting? 
- How does using the `Queue` interface (enqueue/dequeue/size) change how 
  you think about interacting with the queue vs. a standard list?
- Where in this lab would exposing extra `list` operations (like accessing an arbitrary index) have made it easier to introduce a bug, compared to sticking to the stack and queue interfaces?

