# Dictionaries

### What is a Dictionary?

A **dictionary** stores data as key-value pairs.

```python
student = {
    "name": "Alex",
    "age": 21,
    "course": "Python"
}
```

Here:

- `"name"` is a key.
- `"Alex"` is its value.
- Each key maps to a value.

### Dictionary Characteristics

- Mutable: Values can be added, updated, or removed.
- Keys must be unique.
- Values can be duplicated.
- Keys must be hashable.
- Dictionaries preserve insertion order in modern Python.
- Accessing a value is done through its key, not its position.

### Creating Dictionaries

```python
# Empty dictionary
empty = {}

# Dictionary with values
student = {
    "name": "Alex",
    "age": 21
}

# Using dict()
student = dict(name="Alex", age=21)
```

### Accessing Values

```python
student = {
    "name": "Alex",
    "age": 21
}

student["name"]  # "Alex"
```

If the key does not exist, square-bracket access raises a `KeyError`.

### The `get()` Method

`get()` safely retrieves a value and can provide a default.

```python
student = {"name": "Alex"}

student.get("name")        # "Alex"
student.get("age")        # None
student.get("age", 0)     # 0
```

**Golden Note:** Use `get()` when a key may be missing and you want to avoid an error.

### Adding and Updating Values

```python
student = {"name": "Alex", "age": 21}

# Add a new key-value pair
student["course"] = "Python"

# Update an existing value
student["age"] = 22
```

If the key exists, its value is updated. Otherwise, a new pair is added.

### Removing Dictionary Elements

```python
student = {
    "name": "Alex",
    "age": 21,
    "course": "Python"
}

del student["course"]  # Delete a key-value pair

age = student.pop("age")  # Remove and return the value

student.clear()  # Remove all entries
```

### Dictionary Methods

```python
student = {
    "name": "Alex",
    "age": 21
}

student.keys()    # All keys
student.values()  # All values
student.items()   # Key-value pairs
```

These methods return **view objects**, not ordinary lists.

To convert them into lists:

```python
list(student.keys())
list(student.values())
list(student.items())
```

### Iterating Through a Dictionary

```python
student = {
    "name": "Alex",
    "age": 21
}

# Iterate through keys
for key in student:
    print(key)

# Iterate through values
for value in student.values():
    print(value)

# Iterate through key-value pairs
for key, value in student.items():
    print(key, value)
```

Correct the last loop to call the method with parentheses:

```python
for key, value in student.items():
    print(key, value)
```

### Checking Dictionary Membership

```python
student = {"name": "Alex", "age": 21}

"name" in student  # True
"Alex" in student  # False
```

**Important:** Membership checks dictionary keys by default, not values.

To check values:

```python
"Alex" in student.values()  # True
```

---
