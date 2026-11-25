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

