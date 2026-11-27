# Python Tuples, Sets & Dictionaries

> Python provides different collection types for different purposes.  
> Some preserve order, some prevent duplicates, and some store data as key-value pairs.

---

## 1. Tuples

### What is a Tuple?

A **tuple** is an ordered collection of elements that is immutable.

- Ordered: Elements have a defined position.
- Immutable: Elements cannot be replaced, added, or removed after creation.
- Allows duplicates.
- Can store elements of different data types.
- Supports indexing and slicing.

### Creating Tuples

```python
# Empty tuple
empty = ()

# Tuple with multiple elements
point = (3, 4)

# Tuple with mixed data types
data = ("Python", 3, True)

# Single-element tuple
single = (1,)

# Tuple without parentheses (packing)
numbers = 10, 20, 30
```

**Important:** A comma creates a single-element tuple, not the parentheses alone.

```python
value = (5)

print(type(value))  # int

value = (5,)

print(type(value))  # tuple
```

### Tuple Packing and Unpacking

**Packing** means combining multiple values into a tuple.

```python
point = 3, 4
```

**Unpacking** means assigning tuple elements to separate variables.

```python
point = (3, 4)

x, y = point

print(x)  # 3
print(y)  # 4
```

The number of variables must normally match the number of elements.

### Extended Unpacking

The `*` operator collects remaining elements into a list.

```python
numbers = (1, 2, 3, 4)

first, *rest = numbers

print(first)  # 1
print(rest)   # [2, 3, 4]
```

```python
first, *middle, last = (10, 20, 30, 40, 50)

print(first)   # 10
print(middle)  # [20, 30, 40]
print(last)    # 50
```

### Accessing Tuple Elements

```python
numbers = (10, 20, 30, 40)

numbers[0]    # 10
numbers[-1]   # 40
numbers[1:3]  # (20, 30)
```

Tuples support indexing, slicing, membership testing, and iteration.

### Tuple Methods

Tuples have only two built-in methods:

| Method | Purpose |
|---|---|
| `count()` | Counts occurrences of a value |
| `index()` | Returns the first index of a value |

```python
numbers = (10, 20, 10, 30)

numbers.count(10)  # 2
numbers.index(20)  # 1
```

### Tuple Immutability

```python
numbers = (10, 20, 30)

# numbers[0] = 100  # TypeError
```

A tuple cannot be modified after creation.

**Technical Note:** A tuple may contain a mutable object such as a list. The tuple's references cannot be changed, but the list itself may still be modified.

```python
data = (10, [20, 30])

data[1].append(40)

print(data)  # (10, [20, 30, 40])
```

---

## 2. Sets

### What is a Set?

A **set** is a collection of unique elements.

- Duplicate values are automatically removed.
- Sets do not support positional indexing.
- Sets are mutable.
- Elements must be hashable.
- Useful for removing duplicates and performing mathematical set operations.

### Creating Sets

```python
# Set with elements
numbers = {1, 2, 3}

# Duplicate values are removed
numbers = {1, 2, 2, 3}

print(numbers)  # {1, 2, 3}

# Creating a set from a list
numbers = set([1, 2, 2, 3])

# Empty set
empty = set()
```

**Important:** `{}` creates an empty dictionary, not an empty set.

```python
empty_dict = {}
empty_set = set()
```

### Set Operations

Consider two sets:

```python
a = {1, 2, 3}
b = {3, 4, 5}
```

| Operation | Operator | Meaning |
|---|---|---|
| Union | `a \| b` | Elements in either set |
| Intersection | `a & b` | Elements common to both |
| Difference | `a - b` | Elements in `a`, not in `b` |
| Symmetric Difference | `a ^ b` | Elements in either set, but not both |

```python
a | b  # {1, 2, 3, 4, 5}
a & b  # {3}
a - b  # {1, 2}
a ^ b  # {1, 2, 4, 5}
```

**Note:** Set output order is not guaranteed. Do not depend on the displayed order.

### Set Membership

Sets are particularly useful for membership checks.

```python
languages = {"Python", "Java", "C++"}

"Python" in languages      # True
"JavaScript" not in languages  # True
```

### Modifying Sets

```python
numbers = {1, 2, 3}

numbers.add(4)          # Add one element
numbers.update([5, 6])  # Add multiple elements

numbers.remove(2)      # Remove; raises KeyError if absent
numbers.discard(10)    # Remove; no error if absent
numbers.pop()          # Remove and return an arbitrary element
numbers.clear()        # Remove all elements
```

### Removing Duplicates from a List

```python
numbers = [1, 2, 2, 3, 3, 4]

unique_numbers = list(set(numbers))
```

This removes duplicates, but the original order is not guaranteed.

---

