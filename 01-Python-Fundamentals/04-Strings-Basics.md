# Strings in Python

> Working with text and collections: indexing, slicing, methods, iteration, and modification.

A **string (`str`)** is an immutable sequence of Unicode characters used to represent text.

Strings support indexing, slicing, iteration, and several built-in methods.

### Creating Strings

```python
single = 'Hello'
double = "Python"

multi = """This is a
multiline string."""
```

**Convention:** Double quotes("") are commonly preferred for consistency, but single and double quotes work equally well.

Use triple quotes("""   """) for multiline strings.

### Escape Sequences

| Escape | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Tab |
| `\\` | Literal backslash |
| `\"` | Double quote |
| `\'` | Single quote |

```python
text = "Hello\nPython"

print(text)
```

Output:

```text
Hello
Python
```

### Raw Strings

Raw strings treat backslashes as literal characters rather than interpreting most escape sequences.

```python
normal = "Hello\tPython"
raw = r"Hello\tPython"

print(normal)  # Hello    Python
print(raw)     # Hello\tPython
```

**Use case:** Raw strings are useful for file paths and regular expressions.

**Note:** A raw string cannot end with an odd number of backslashes.


## 2. String Operations

Strings support basic operations such as concatenation, repetition, and length calculation.

```python
greeting = "Hello" + " " + "Python"
repeat = "Hi! " * 3
length = len("Python")
```

| Operation | Result |
|---|---|
| `"Hello" + "Python"` | `"HelloPython"` |
| `"Hi! " * 3` | `"Hi! Hi! Hi! "` |
| `len("Python")` | `6` |

**Remember:** `len()` returns the number of characters in a string, not its memory size in bytes.

---

## 3. String Indexing & Slicing

Strings are sequences, so individual characters can be accessed using indexes.

```python
text = "Python"

text[0]      # 'P'
text[1]      # 'y'
text[-1]     # 'n'
text[-2]     # 'o'
```

### Slicing

```python
text = "Python"

text[1:4]    # 'yth'
text[:3]     # 'Pyt'
text[3:]     # 'hon'
text[::2]    # 'Pto'
text[::-1]   # 'nohtyP'
```

### Slicing Syntax

```python
sequence[start : stop : step]
```

- `start` → Starting index, included
- `stop` → Ending index, excluded
- `step` → Interval between elements

**Golden Note:** The stop index is always excluded in ordinary slicing.

### String Immutability

Strings cannot be modified directly after creation.

```python
text = "Python"

# text[0] = "J"  # TypeError
```

String methods return new strings instead of modifying the original.

---

