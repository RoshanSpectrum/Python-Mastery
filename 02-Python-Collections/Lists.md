# Getting Started with Collections

A collection is a container used to store multiple items.

Python provides several built-in collection types.

| Collection | Characteristics |
|---|---|
| `list` | Ordered, mutable, allows duplicates |
| `tuple` | Ordered, immutable, allows duplicates |
| `set` | Unique elements, unordered |
| `dict` | Key-value pairs, mutable |

Strings are also sequences and can be iterated over.

### Common Collection Operations

```python
items = ["Python", "Java", "C++"]

print(len(items))          # 3
print("Python" in items)  # True
```

| Operation | Purpose |
|---|---|
| `len()` | Returns the number of elements |
| `in` | Checks membership |
| `for` | Iterates through elements |
| Indexing | Accesses an element by position |
| Slicing | Extracts a portion of a sequence |

**Important distinction:** An iterable is an object that can provide its elements one at a time. Lists, strings, tuples, and many other objects are iterable.

---



# Lists in Python

A **list (`list`)** is an ordered, mutable collection that can store elements of different data types.

Lists are one of the most frequently used data structures in Python.

### Creating Lists

```python
empty = []
numbers = [10, 20, 30]

mixed = [1, "Python", 3.14, True]
```

Lists can contain:
- Integers
- Strings
- Floats
- Booleans
- Other lists
- Mixed data types

### Basic List Operations

```python
fruits = ["apple", "banana", "orange"]

fruits[0]       # 'apple'
fruits[-1]      # 'orange'
fruits[1:3]     # ['banana', 'orange']

"banana" in fruits  # True
len(fruits)         # 3
```

### Lists Are Mutable

```python
fruits = ["apple", "banana", "orange"]

fruits[1] = "mango"

print(fruits)
# ['apple', 'mango', 'orange']
```

Unlike strings, lists allow direct modification of their elements.

---

## List Methods

| Method | Purpose |
|---|---|
| `append(x)` | Adds one element to the end |
| `insert(i, x)` | Inserts an element at a specified index |
| `extend(iterable)` | Adds elements from an iterable |
| `remove(x)` | Removes the first matching value |
| `pop()` | Removes and returns an element |
| `clear()` | Removes all elements |
| `index(x)` | Returns the index of the first match |
| `count(x)` | Counts occurrences |
| `sort()` | Sorts the list in place |
| `reverse()` | Reverses the list in place |
| `copy()` | Creates a shallow copy |

### Append vs Insert vs Extend

```python
numbers = [10, 20, 30]

numbers.append(40)
# [10, 20, 30, 40]

numbers.insert(1, 15)
# [10, 15, 20, 30, 40]

numbers.extend([50, 60])
# [10, 15, 20, 30, 40, 50, 60]
```

**Remember:**

- `append()` adds one object.
- `insert()` adds one object at a specified position.
- `extend()` adds elements from an iterable.

### Remove vs Pop

```python
fruits = ["apple", "banana", "orange"]

fruits.remove("banana")
# Removes the value 'banana'

last = fruits.pop()
# Removes and returns 'orange'
```

| `remove()` | `pop()` |
|---|---|
| Removes by value | Removes by index |
| Returns `None` | Returns removed element |
| Raises `ValueError` if absent | Raises `IndexError` if index is invalid |

---

## List Iteration

Lists are iterable, so their elements can be processed using loops.

```python
fruits = ["apple", "banana", "orange"]

for fruit in fruits:
    print(fruit)
```

Output:

```text
apple
banana
orange
```

Iteration is useful for:
- Processing each element
- Searching for values
- Performing calculations
- Transforming data

---

