## Function Polymorphism

### What is Polymorphism?

**Polymorphism** means "many forms".

In Python, the same function or operation can work with different types of objects, producing behaviour appropriate to each type.

A function does not always need to be rewritten for every data type.

### Example 1 — Built-in `len()`

The same function works with different objects:

```python
print(len("Python"))       # 6
print(len([10, 20, 30]))   # 3
print(len((1, 2, 3, 4)))   # 4
```

`len()` accepts different sequence types and returns the number of elements.

### Example 2 — Same Function, Different Data Types

```python
def combine(a, b):
    return a + b

print(combine(10, 20))          # 30
print(combine("Hello ", "Python"))  # Hello Python
```

The same function works with integers and strings because the `+` operator supports different behaviours for these types.

### Example 3 — Polymorphism Through a Common Operation

```python
def display_length(item):
    print(len(item))

display_length("Python")
display_length([1, 2, 3])
display_length((10, 20))
```

The function accepts different objects, provided they support the operation being used.

**Important:** Polymorphism does not mean every type can be used with every function. The object must support the operation required by the function.

---

## 6. Notes

- `def` is used to define a function.
- A function executes when it is called.
- Parameters are defined in the function; arguments are passed during the call.
- `return` sends a result back and ends the current function execution.
- `print()` displays output but does not return that displayed value.
- Functions without an explicit return value return `None`.
- Default parameters provide fallback values.
- Positional arguments depend on order.
- Keyword arguments use parameter names.
- Polymorphism allows the same function or operation to work with different types.
- Python supports polymorphism through its dynamic and object-oriented behaviour.

---

## 7. Quick Revision

```python
# Basic function
def greet(name):
    return "Hello " + name

# Default parameter
def welcome(name="Bro"):
    return "Welcome " + name

# Multiple parameters
def add(a, b):
    return a + b

# Positional call
add(10, 20)

# Keyword call
add(b=20, a=10)

# Polymorphism
def combine(a, b):
    return a + b

combine(10, 20)
combine("Hello ", "Python")
```

**Core Idea:**

A function receives inputs through parameters, performs a task, and may return a result. With polymorphism, the same function or operation can work with different kinds of objects when they support the required behaviour.
