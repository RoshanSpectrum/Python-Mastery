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
