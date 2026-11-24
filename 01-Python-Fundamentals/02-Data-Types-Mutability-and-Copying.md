# Day 02 — Python Data Types, Mutability & Memory Management

> Understanding Python objects, references, mutability, copying, and slicing.

## 1. Python Data Types

Every value in Python is an object, and every object has a specific data type.

Python is dynamically typed, meaning we don't need to explicitly declare a variable's type. Python determines it at runtime.

### Built-in Data Types

| Category | Data Types | Example |
|---|---|---|
| Numeric | `int`, `float`, `complex` | `10`, `3.14`, `2+3j` |
| Boolean | `bool` | `True`, `False` |
| Text | `str` | `"Python"` |
| Sequence | `list`, `tuple`, `range` | `[1, 2]`, `(1, 2)` |
| Mapping | `dict` | `{"name": "Roshan"}` |
| Set | `set`, `frozenset` | `{1, 2, 3}` |
| Binary | `bytes`, `bytearray`, `memoryview` | `b"Hello"` |
| None | `NoneType` | `None` |

### Checking Data Types

Use the built-in `type()` function:

```python
x = 100
print(type(x))       # <class 'int'>

name = "Python"
print(type(name))    # <class 'str'>
```

Use `isinstance()` to check whether an object belongs to a particular type or class.

```python
x = 100
print(isinstance(x, int))  # True
```

**Remember:** A variable is a name that refers to an object. The object has the type, not the variable name itself.

---

## 2. Mutable vs Immutable Objects

Mutability refers to whether an object's state or contents can be changed after it is created.

### Mutable Objects

Mutable objects can be modified after creation without creating a new object.

**Common mutable types:**

- `list`
- `dict`
- `set`
- `bytearray`

Example:

```python
numbers = [10, 20, 30]

numbers[0] = 100

print(numbers)
# [100, 20, 30]
```

The existing list object is modified.

### Immutable Objects

Immutable objects cannot be modified after creation.

**Common immutable types:**

- `int`
- `float`
- `bool`
- `str`
- `tuple`
- `frozenset`
- `bytes`

Example:

```python
name = "Python"

name = name + " Programming"

print(name)
# Python Programming
```

The original string was not modified. A new string object was created, and the variable `name` was made to refer to it.

### Quick Comparison

| Mutable | Immutable |
|---|---|
| Can be modified after creation | Cannot be modified after creation |
| Existing object can change | A modification creates another object |
| Examples: list, dict, set | Examples: int, str, tuple |
| Can be modified through shared references | Shared references cannot modify the object itself |

**Important exception:**

A tuple is immutable, but it can contain mutable objects.

```python
data = (10, [20, 30])

data[1].append(40)

print(data)
# (10, [20, 30, 40])
```

The tuple's structure remains unchanged, but the list inside it is mutable.

---

## 3. Python References & Object Identity

Python variables do not directly contain objects. They hold references to objects.

Think of a variable as a label attached to an object.

```python
a = [10, 20, 30]
b = a

b.append(40)

print(a)  # [10, 20, 30, 40]
print(b)  # [10, 20, 30, 40]
```

Why did both variables change?

Because `a` and `b` refer to the same list object.

### Understanding Object Identity

Python provides the `id()` function to obtain an object's identity.

```python
a = [10, 20, 30]
b = a

print(id(a))
print(id(b))
```

Both produce the same identity because they refer to the same object.

Use `is` to check whether two references point to the same object.

```python
print(a is b)  # True
```

**Remember the difference:**

- `==` checks whether two objects have equal values.
- `is` checks whether two references point to the same object.

---

## 4. Reference Counting & Memory Management

Python manages object memory automatically.

In CPython, one important memory-management mechanism is **Reference Counting**.

### What is Reference Counting?

Reference counting keeps track of how many references point to an object.

When references to an object are created, its reference count generally increases. When references are removed, the count generally decreases.

Example:

```python
import sys

a = [10, 20, 30]

print(sys.getrefcount(a))
```

`sys.getrefcount()` returns the current reference count, but remember that passing the object to this function temporarily creates an additional reference.

### Understanding References

```python
a = [10, 20, 30]

b = a
c = a

del b
del c
```

Initially, three variable names refer to the same list.

After deleting `b` and `c`, only `a` remains among these variable references.

**Important observations:**

- `del` removes a reference or name; it does not directly destroy an object.
- An object becomes eligible for deallocation when it is no longer reachable.
- Reference counting is an important part of CPython's memory management.
- Python also uses garbage collection to handle reference cycles.

**Technical note:** Reference counting is an implementation detail of CPython, not a universal requirement for every Python implementation.

---

## 5. Copying Objects in Python

Copying is important when working with mutable objects.

There are two major types of copying:

### A. Shallow Copy

A shallow copy creates a new outer object but keeps references to the nested objects.

```python
import copy

original = [[10, 20], [30, 40]]

new_copy = copy.copy(original)

new_copy[0][0] = 100

print(original)
# [[100, 20], [30, 40]]

print(new_copy)
# [[100, 20], [30, 40]]
```

Why?

- The outer lists are different objects.
- The inner lists are shared between both objects.
- Modifying a shared inner list affects both.

### B. Deep Copy

A deep copy recursively copies the objects contained inside the original object.

```python
import copy

original = [[10, 20], [30, 40]]

new_copy = copy.deepcopy(original)

new_copy[0][0] = 100

print(original)
# [[10, 20], [30, 40]]

print(new_copy)
# [[100, 20], [30, 40]]
```

The nested lists are also copied, so modifying the copied structure does not affect the original in this example.

### Shallow Copy vs Deep Copy

| Shallow Copy | Deep Copy |
|---|---|
| Creates a new outer object | Creates a recursively copied structure |
| Nested objects are shared | Nested objects are copied |
| Less copying work | Generally more copying work |
| `copy.copy()` | `copy.deepcopy()` |

### Other Ways to Create Copies

```python
a = [10, 20, 30]

b = a.copy()
c = a[:]
d = list(a)
```

All three create shallow copies of the list.

**Golden Note:** Assignment (`b = a`) does not create a copy. It creates another reference to the same object.

---

## 6. Slicing in Python

Slicing is used to extract a portion of a sequence, such as a string, list, or tuple.

### Basic Syntax

```python
sequence[start : stop : step]
```

| Parameter | Meaning |
|---|---|
| `start` | Starting index (included) |
| `stop` | Ending index (excluded) |
| `step` | Interval between elements |

Example:

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])
# [20, 30, 40]
```

Index `1` is included, while index `4` is excluded.

### Different Slicing Techniques

```python
numbers = [10, 20, 30, 40, 50]

numbers[1:4]    # [20, 30, 40]
numbers[:3]     # [10, 20, 30]
numbers[2:]     # [30, 40, 50]
numbers[::2]    # [10, 30, 50]
numbers[::-1]   # [50, 40, 30, 20, 10]
numbers[:]      # [10, 20, 30, 40, 50]
```

### Negative Indexing

Negative indexing starts counting from the end of a sequence.

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[-1])  # 50
print(numbers[-2])  # 40
```

### Slicing and Copying

An important connection:

Slicing a list creates a new list object, but it is a shallow copy.

```python
a = [10, 20, 30]
b = a[:]

b[0] = 100

print(a)  # [10, 20, 30]
print(b)  # [100, 20, 30]
```

However, nested mutable objects are still shared.

```python
a = [[10, 20], [30, 40]]
b = a[:]

b[0][0] = 100

print(a)
# [[100, 20], [30, 40]]
```

**Remember:** Slicing creates a new outer list, not a completely independent copy of all nested objects.

---

## 7. Quick Revision — Golden Notes ⭐

1. Every value in Python is an object with a type and identity.
2. Mutable objects can be modified; immutable objects cannot.
3. Variables are references to objects, not containers that directly store their values.
4. `id()` returns an object's identity; `is` checks object identity.
5. `==` checks value equality, whereas `is` checks identity.
6. CPython uses reference counting and garbage collection for memory management.
7. Assignment creates another reference, not a copy.
8. Shallow copy creates a new outer object but shares nested objects.
9. Deep copy recursively copies nested objects.
10. List slicing creates a shallow copy of the original list.
11. Strings and tuples are immutable, but tuples can contain mutable objects.
12. `del` removes a reference or binding; it does not necessarily destroy the object immediately.

---

## 8. Concept Connection Map

```text
             PYTHON OBJECTS
                   |
          +--------+--------+
          |                 |
       MUTABLE           IMMUTABLE
          |                 |
      list, dict         int, str
      set, etc.          tuple, etc.
          |
          v
       REFERENCES
          |
          v
    REFERENCE COUNTING
          |
          v
     MEMORY MANAGEMENT


       COPYING OBJECTS
             |
       +-----+-----+
       |           |
    SHALLOW      DEEP
       |           |
  Nested refs   Recursive
   shared        copying


          SLICING
             |
       New sequence
             |
       Shallow copy
       (for a list)
```

**End of Day 02**

*Understand objects. Track references. Know what changes and what doesn't.*
