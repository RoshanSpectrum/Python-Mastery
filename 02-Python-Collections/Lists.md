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

## List Index Assignment vs Slice Assignment

This is an important observation when working with mutable sequences.

### A. Index Assignment

```python
numbers = [10, 20, 30]

numbers[1] = 100

print(numbers)
# [10, 100, 30]
```

Index assignment replaces one element with one object.

### B. Slice Assignment

```python
numbers = [10, 20, 30]

numbers[1:2] = [100, 200]

print(numbers)
# [10, 100, 200, 30]
```

Here, one selected element is replaced by two elements.

### Why Does Slice Assignment Behave Differently?

```python
numbers = [10, 20, 30]

numbers[1:2] = "ABC"

print(numbers)
# [10, 'A', 'B', 'C', 30]
```

The explanation:

1. `"ABC"` is a string.
2. Strings are iterable.
3. Slice assignment accepts an iterable of replacement elements.
4. Python inserts the characters individually into the list.

### Replacing the Entire Element

```python
numbers = [10, 20, 30]

numbers[1:2] = ["ABC"]

print(numbers)
# [10, 'ABC', 30]
```

The replacement list contains one element, so the slice is replaced with one element.

### Slice Assignment Can Change List Length

```python
numbers = [10, 20, 30]

numbers[1:2] = [100, 200, 300]

print(numbers)
# [10, 100, 200, 300, 30]
```

Replacing one element with three elements increases the list length.

```python
numbers[1:2] = []

print(numbers)
# [10, 300, 30]
```

An empty replacement iterable deletes the selected slice.

**Note:** Slice assignment can replace, expand, or delete elements. Unlike ordinary index assignment, the replacement length does not have to match the selected slice length.

---

## Strings vs Lists — Quick Comparison

| Feature | String (`str`) | List (`list`) |
|---|---|---|
| Represents | Text | Collection of elements |
| Mutable | No | Yes |
| Ordered | Yes | Yes |
| Allows duplicates | Yes | Yes |
| Indexing | Yes | Yes |
| Slicing | Yes | Yes |
| Iteration | Yes | Yes |
| Direct element modification | No | Yes |
| Slice result | New string | New shallow list |

---

## Imp Points

1. Strings are immutable sequences of Unicode characters.
2. Lists are ordered, mutable collections that allow duplicates.
3. `len()` returns the number of elements in a collection.
4. `in` checks whether an element exists in a collection.
5. Strings support indexing, slicing, and iteration.
6. `split()` converts a string into a list.
7. `join()` combines iterable strings using a separator.
8. `append()` adds one object; `extend()` adds elements from an iterable.
9. `remove()` deletes by value; `pop()` removes and returns an element.
10. List slicing creates a shallow copy.
11. Index assignment replaces one element.
12. Slice assignment accepts an iterable and can change the list's length.
13. Strings are iterable, which explains character-wise slice assignment.
14. Lists can contain mixed data types and nested collections.

---
