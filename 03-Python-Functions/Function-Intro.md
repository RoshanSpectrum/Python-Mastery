# Functions In Python

> Functions help us organise code into reusable blocks. Instead of writing the same logic repeatedly, we define it once and call it whenever required.

---

## 1. What is a Function?

A **function** is a reusable block of code designed to perform a particular task.

Functions help us:

- Reuse code without rewriting it.
- Break large programs into smaller parts.
- Improve readability and organisation.
- Reduce repetition.
- Make debugging and testing easier.

### Basic Function Syntax

```python
def function_name(parameters):
    # Function body
    return result
```
| Keyword / Component | Purpose |
|---|---|
| `def` | Defines a function |
| `function_name` | Name used to call the function |
| `parameters` | Inputs accepted by the function |
| Function body | Statements executed when called |
| `return` | Sends a result back to the caller |

### Defining and Calling a Function

```python
def greet():
    return "Hello!"

message = greet()

print(message)
```

**Output:**

```text
Hello!
```

A function definition does not execute its body immediately. The body executes when the function is called.

```python
def greet():
    print("Hello!")

greet()  # Function call
```

### Parameters and Arguments

```python
def greet(name):
    return "Hello " + name

greet("Python")
```

- `name` is a **parameter**.
- `"Python"` is an **argument**.

Parameters act as variables that receive values during a function call.

---

## 2. The `return` Statement

The `return` statement sends a value from the function back to the place where it was called.

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)  # 30
```

### `return` vs `print`

| `return` | `print()` |
|---|---|
| Sends a value back to the caller | Displays a value on the screen |
| The result can be stored or reused | Mainly produces visible output |
| Ends the function execution | Does not automatically end the function |

```python
def calculate():
    return 10 + 20

result = calculate() * 2

print(result)  # 60
```

**Golden Note:** A function that does not explicitly return a value returns `None` by default.

```python
def display():
    print("Welcome")

result = display()

print(result)  # None
```

---

## 3. Default Parameters

A **default parameter** has a predefined value that is used when the caller does not provide an argument for it.

```python
def greet(user="Bro"):
    return "Hello " + user + "!"

print(greet("Python"))
print(greet())
```

**Output:**

```text
Hello Python!
Hello Bro!
```

When an argument is supplied, it replaces the default value for that call.

### Important Rule

Parameters with default values must come after parameters without default values.

```python
# Correct
def calculate(price, tax_rate=0.08):
    return price + (price * tax_rate)
```

```python
# Incorrect
# def calculate(tax_rate=0.08, price):
#     pass
```

---

## 4. Functions with Multiple Parameters

A function can accept multiple parameters to perform calculations using several inputs.

```python
def calculate_total(price, tax_rate):
    return price + (price * tax_rate)

print(calculate_total(100, 0.08))
```

**Output:**

```text
108.0
```

Here:

- `price` receives `100`.
- `tax_rate` receives `0.08`.
- The function calculates the price including tax.

### Positional Arguments

Values are assigned according to their position in the function definition.

```python
def calculate_total(price, tax_rate):
    return price + (price * tax_rate)

calculate_total(100, 0.08)
```

The first argument goes to `price`, and the second goes to `tax_rate`.

### Keyword Arguments

Values are assigned using parameter names.

```python
calculate_total(tax_rate=0.08, price=100)
```

The order does not matter when arguments are passed using their parameter names.

### Positional vs Keyword Arguments

| Positional | Keyword |
|---|---|
| Assignment depends on position | Assignment depends on parameter name |
| Order matters | Order generally does not matter |
| `calculate_total(100, 0.08)` | `calculate_total(price=100, tax_rate=0.08)` |

**Note:** Positional arguments must come before keyword arguments in a function call.

```python
calculate_total(100, tax_rate=0.08)  # Correct
```

---

