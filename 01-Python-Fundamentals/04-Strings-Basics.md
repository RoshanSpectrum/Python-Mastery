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


## 4. String Methods

| Method | Purpose | Example |
|---|---|---|
| `.upper()` | Converts to uppercase | `"python".upper()` → `"PYTHON"` |
| `.lower()` | Converts to lowercase | `"PYTHON".lower()` → `"python"` |
| `.strip()` | Removes surrounding whitespace | `"  hello  ".strip()` → `"hello"` |
| `.replace()` | Replaces occurrences | `"banana".replace("na", "ha")` → `"bahaha"` |
| `.split()` | Splits into a list | `"red blue".split()` → `["red", "blue"]` |
| `.join()` | Joins strings | `"-".join(["red", "blue"])` → `"red-blue"` |
| `.find()` | Finds first occurrence | `"Python".find("th")` → `2` |
| `.count()` | Counts occurrences | `"banana".count("a")` → `3` |

### Practical Example

```python
text = "  Python Programming  "

print(text.lower())
print(text.upper())
print(text.strip())
print(text.replace("Python", "Java"))
```

### Split & Join — Important Connection

```python
languages = "Python, Java, C++"

language_list = languages.split(", ")

print(language_list)
# ['Python', 'Java', 'C++']
```

`split()` converts a string into a list.

```python
languages = ["Python", "Java", "C++"]

result = " | ".join(languages)

print(result)
# Python | Java | C++
```

`join()` combines strings from an iterable into a single string.

**Remember:** `join()` is called on the separator string, not on the list.

### Find & Count

```python
text = "Python is easy to learn"

print(text.find("easy"))    # 10
print(text.find("Java"))   # -1
print(text.count("o"))     # 2
```

- `.find()` returns the index of the first occurrence.
- `.find()` returns `-1` when the substring is not found.
- `.count()` counts non-overlapping occurrences.

---

## 5. String Formatting

String formatting allows us to insert variables and expressions into text.

### A. f-Strings — Recommended

```python
language = "Python"
version = 3.14

print(f"Learning {language}")
print(f"Version: {version}")
print(f"Next version: {version + 1}")
```

Output:

```text
Learning Python
Version: 3.14
Next version: 4.14
```

f-strings allow expressions inside curly braces.

```python
number = 25

print(f"Square: {number ** 2}")
print(f"Debug: {number=}")
```

Output:

```text
Square: 625
Debug: number=25
```

### B. `format()` Method

```python
template = "Learning {language} version {version}"

result = template.format(
    language="Python",
    version=3.14
)

print(result)
```

**Best practice:** Use f-strings for most modern Python formatting tasks.

---
