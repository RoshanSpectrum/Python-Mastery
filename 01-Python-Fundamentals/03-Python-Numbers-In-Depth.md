# Python Numbers <-> A Deep Snap

> Understanding numeric data types, number representation, arithmetic operations, precision, and numerical behaviour in Python.

## 1. Introduction to Numbers in Python

Python provides built-in numeric types to represent different kinds of numbers.

There are three primary numeric types:

| Type | Description | Example |
|---|---|---|
| `int` | Integer numbers | `100`, `-25`, `0` |
| `float` | Floating-point numbers | `3.14`, `-2.5` |
| `complex` | Complex numbers | `3 + 4j` |

Python is dynamically typed, so we don't need to specify the numeric type explicitly.

```python
a = 100
b = 3.14
c = 2 + 3j

print(type(a))  # <class 'int'>
print(type(b))  # <class 'float'>
print(type(c))  # <class 'complex'>
```

---

## 2. Integer (`int`)

An integer represents a whole number without a decimal or fractional part.

```python
a = 100
b = -250
c = 0

print(type(a))  # <class 'int'>
```

### Important Characteristics

- Supports positive, negative, and zero values.
- Python integers have arbitrary precision.
- They are immutable.
- Their size is limited by available memory rather than a fixed 32-bit or 64-bit integer range.

### Arbitrary Precision

Unlike languages where integers commonly have fixed-width storage, Python integers can grow beyond the traditional 32-bit and 64-bit limits.

```python
x = 999999999999999999999999999999999999999

print(x)
print(type(x))  # <class 'int'>
```

Python can handle very large integers, subject to available memory and implementation limits.

### Integer Representation

Python supports different number systems through integer literals.

| Number System | Prefix | Example |
|---|---|---|
| Binary | `0b` | `0b1010` |
| Octal | `0o` | `0o12` |
| Decimal | No prefix | `10` |
| Hexadecimal | `0x` | `0xA` |

All the following represent the decimal value 10:

```python
a = 10
b = 0b1010
c = 0o12
d = 0xA

print(a, b, c, d)
# 10 10 10 10
```

### Number Conversion

Use `int()` to convert compatible values into integers.

```python
print(int(10.8))      # 10
print(int("250"))     # 250
print(int(-5.9))      # -5
```

**Important:** `int()` truncates the fractional part towards zero. It does not round to the nearest integer.

---

## 3. Floating-Point (`float`)

A float represents numbers containing a fractional or decimal component.

```python
a = 3.14
b = -12.5
c = 5.0

print(type(a))  # <class 'float'>
```

Even if a number has no visible fractional part, writing it with a decimal point makes it a float.

```python
a = 10
b = 10.0

print(type(a))  # int
print(type(b))  # float
```

### Scientific Notation

Python supports scientific notation using `e` or `E`.

```python
a = 2.5e3
b = 4.2e-2

print(a)  # 2500.0
print(b)  # 0.042
```

Here:
- `2.5e3` means 2.5 × 10³.
- `4.2e-2` means 4.2 × 10⁻².

### Floating-Point Precision

One important characteristic of floating-point numbers is that some decimal values cannot be represented exactly in binary.

```python
a = 0.1
b = 0.2

print(a + b)
# 0.30000000000000004
```

Why does this happen?

Computers represent floating-point numbers using binary fractions. Some decimal fractions have repeating binary representations, resulting in small precision errors.

### Floating-Point Representation

Python's standard `float` in CPython generally uses the IEEE 754 binary64 format.

It typically provides:
- 64-bit storage.
- Approximately 15–17 significant decimal digits of precision.
- A large range of representable values.

### Handling Floating-Point Comparisons

Avoid relying on exact equality when comparing calculated floating-point results.

Use `math.isclose()` when approximate numerical equality is appropriate.

```python
import math

a = 0.1 + 0.2
b = 0.3

print(math.isclose(a, b))
# True
```

**Golden Note:** Floating-point numbers are approximate representations, not exact decimal storage.

---

## 4. Complex Numbers (`complex`)

Complex numbers contain two components:

- Real part
- Imaginary part

Python uses `j` to represent the imaginary component.

```python
z = 3 + 4j

print(z.real)  # 3.0
print(z.imag)  # 4.0
print(type(z)) # <class 'complex'>
```

### Basic Operations

```python
a = 2 + 3j
b = 1 + 2j

print(a + b)  # (3+5j)
print(a - b)  # (1+1j)
print(a * b)  # (-4+7j)
```

### Complex Conjugate

The conjugate of a complex number changes the sign of its imaginary component.

```python
z = 3 + 4j

print(z.conjugate())
# (3-4j)
```

Complex numbers are useful in mathematics, electrical engineering, signal processing, and scientific computing.

---

## 5. Arithmetic Operators

Python provides several operators to perform mathematical operations.

| Operator | Operation | Example | Result |
|---|---|---|---|
| `+` | Addition | `10 + 5` | `15` |
| `-` | Subtraction | `10 - 5` | `5` |
| `*` | Multiplication | `10 * 5` | `50` |
| `/` | True division | `10 / 4` | `2.5` |
| `//` | Floor division | `10 // 4` | `2` |
| `%` | Modulus | `10 % 4` | `2` |
| `**` | Exponentiation | `2 ** 3` | `8` |

### True Division (`/`)

Returns the division result as a floating-point number.

```python
print(10 / 2)  # 5.0
print(10 / 3)  # 3.333333...
```

### Floor Division (`//`)

Returns the mathematical floor of the division result.

```python
print(10 // 3)   # 3
print(-10 // 3)  # -4
```

**Important:** Floor division rounds towards negative infinity, not towards zero.

### Modulus (`%`)

Returns the remainder after division.

```python
print(10 % 3)   # 1
print(-10 % 3)  # 2
```

Python's division and modulus operators follow this relationship:

`a == (a // b) * b + (a % b)`

### Exponentiation (`**`)

Used to calculate powers.

```python
print(2 ** 3)   # 8
print(5 ** 2)   # 25
print(2 ** -2)  # 0.25
```

---

## 6. Operator Precedence

When multiple operators appear in an expression, Python follows operator precedence rules.

| Priority | Operators |
|---|---|
| Highest | `()` |
|  | `**` |
|  | `+x`, `-x`, `~x` |
|  | `*`, `/`, `//`, `%` |
|  | `+`, `-` |
|  | Comparisons |
| Lowest | Boolean operators such as `not`, `and`, `or` |

Example:

```python
result = 10 + 5 * 2

print(result)
# 20
```

Multiplication happens before addition.

Use parentheses to make expressions easier to understand.

```python
result = (10 + 5) * 2

print(result)
# 30
```

**Important:** Exponentiation is right-associative.

```python
print(2 ** 3 ** 2)
# 512

# Equivalent to:
print(2 ** (3 ** 2))
```

---

## 7. Augmented Assignment Operators

Augmented assignment combines an arithmetic operation with assignment.

| Operator | Equivalent Expression |
|---|---|
| `+=` | `x = x + value` |
| `-=` | `x = x - value` |
| `*=` | `x = x * value` |
| `/=` | `x = x / value` |
| `//=` | `x = x // value` |
| `%=` | `x = x % value` |
| `**=` | `x = x ** value` |

Example:

```python
x = 10

x += 5
print(x)  # 15

x *= 2
print(x)  # 30

x **= 2
print(x)  # 900
```

**Technical observation:** Augmented assignment is not always identical to writing an ordinary assignment expression. For mutable objects, operators such as `+=` may modify an existing object in place.

---

## 8. Type Conversion in Numeric Operations

Python supports operations between different numeric types.

A common rule is that arithmetic involving different built-in numeric types may promote the result to a wider numeric type.

```python
a = 10
b = 2.5

result = a + b

print(result)       # 12.5
print(type(result)) # <class 'float'>
```

### Explicit Conversion

```python
a = 10.8

print(int(a))       # 10
print(float(10))    # 10.0
print(complex(10))  # (10+0j)
```

**Important:** Converting a float to an integer using `int()` truncates the fractional part.

---

## 9. Useful Built-in Numeric Functions

Python provides several built-in functions for numerical calculations.

| Function | Purpose | Example |
|---|---|---|
| `abs()` | Absolute value | `abs(-10)` → `10` |
| `round()` | Rounds a number | `round(3.14159, 2)` → `3.14` |
| `pow()` | Calculates powers | `pow(2, 3)` → `8` |
| `divmod()` | Returns quotient and remainder | `divmod(10, 3)` → `(3, 1)` |
| `min()` | Smallest value | `min(2, 5, 1)` → `1` |
| `max()` | Largest value | `max(2, 5, 1)` → `5` |
| `sum()` | Adds iterable values | `sum([1, 2, 3])` → `6` |

### Understanding `round()`

```python
print(round(3.14159, 2))
# 3.14

print(round(10.5))
# 10

print(round(11.5))
# 12
```

Python generally uses round-half-to-even behaviour for exact halfway cases.

### Understanding `divmod()`

```python
print(divmod(17, 5))
# (3, 2)
```

It returns a tuple containing:

`(quotient, remainder)`

---

## 10. Advanced Numeric Modules

Python also provides specialized modules for numerical operations.

| Module | Purpose |
|---|---|
| `math` | Mathematical functions and constants |
| `decimal` | Decimal arithmetic with configurable precision |
| `fractions` | Exact rational number representation |
| `random` | Pseudo-random number generation |

### A. Math Module

```python
import math

print(math.sqrt(25))  # 5.0
print(math.factorial(5))  # 120
print(math.ceil(4.2))  # 5
print(math.floor(4.8)) # 4
print(math.pi)
```

### B. Decimal Module

Useful when decimal arithmetic and controlled decimal precision are important.

```python
from decimal import Decimal

a = Decimal("0.1")
b = Decimal("0.2")

print(a + b)
# 0.3
```

**Important:** Construct Decimal values from strings when you need the intended decimal value. Creating them directly from floats can preserve the float's approximation.

### C. Fractions Module

Represents rational numbers as exact fractions.

```python
from fractions import Fraction

a = Fraction(1, 3)
b = Fraction(1, 6)

print(a + b)
# 1/2
```

---

## 11. Important Internal Concepts

### A. Integer Immutability

Python integers are immutable objects.

```python
a = 10
b = a

a = a + 5

print(a)  # 15
print(b)  # 10
```

The operation creates or produces an integer object representing the new value and rebinds `a` to it. The original integer remains unchanged.

### B. Boolean Is a Subclass of Integer

In Python, `bool` is a subclass of `int`.

```python
print(isinstance(True, int))  # True

print(True + True)  # 2
print(False + 10)  # 10
```

Internally:

- `True` behaves numerically like `1`.
- `False` behaves numerically like `0`.

Although this behaviour is valid, use booleans for logical meaning rather than relying on them as ordinary integers.

### C. Integer vs Float Memory Behaviour

Python integers can grow to arbitrary precision, whereas standard CPython floats generally use fixed-size binary64 representation.

```python
import sys

a = 10
b = 10.0

print(sys.getsizeof(a))
print(sys.getsizeof(b))
```

`sys.getsizeof()` reports the shallow memory size of an object in bytes for the current Python implementation. The results are implementation-dependent.

---

## 12. Golden Notes ⭐

1. Python has three primary built-in numeric types: `int`, `float`, and `complex`.
2. Python integers support arbitrary precision, subject to available memory.
3. Standard CPython floats generally use IEEE 754 binary64 representation.
4. Floating-point calculations can produce small precision errors.
5. Use `math.isclose()` for appropriate approximate comparisons.
6. `int()` truncates towards zero; it does not perform normal rounding.
7. `/` performs true division, whereas `//` performs floor division.
8. Floor division rounds towards negative infinity.
9. `%` returns the remainder and follows Python's floor-division rules.
10. `**` is the exponentiation operator and is right-associative.
11. `Decimal` is useful for controlled decimal arithmetic.
12. `Fraction` provides exact rational number representation.
13. `bool` is a subclass of `int`.
14. Numeric objects such as integers and floats are immutable.

---

## 13. Quick Revision Cheat Sheet

| Concept | Remember |
|---|---|
| Integer | Whole numbers; arbitrary precision |
| Float | Approximate binary floating-point |
| Complex | Real + imaginary components |
| `0b` | Binary |
| `0o` | Octal |
| `0x` | Hexadecimal |
| `/` | True division |
| `//` | Floor division |
| `%` | Modulus |
| `**` | Exponentiation |
| `abs()` | Absolute value |
| `divmod()` | Quotient and remainder |
| `Decimal` | Controlled decimal arithmetic |
| `Fraction` | Rational numbers |
| `isclose()` | Approximate float comparison |
| `bool` | Subclass of `int` |

### Note

Python's numeric system includes basic arithmetic. Understanding integer precision, floating-point representation, type conversion, operator behaviour, and specialized numeric modules helps write more reliable programs more specifically in scientific computing, financial applications, and algorithm development.

**Learn the numbers. Understand the precision. Master the operations.**
