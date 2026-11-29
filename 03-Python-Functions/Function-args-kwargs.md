# `*args` and `**kwargs` in Python

`*args` and `**kwargs` allow a function to accept a flexible, arbitrary number of inputs when you do not know ahead of time how many arguments will be passed[cite: 13].

| Syntax | Full Name | Collects | Data Type Inside Function |
| :--- | :--- | :--- | :--- |
| `*args` | Arbitrary Positional Arguments | Extra values without names | `tuple` |
| `**kwargs` | Arbitrary Keyword Arguments | Extra `key=value` pairs | `dict` |

## 1. `*args` (Arbitrary Positional Arguments)

Use `*args` to pass any number of positional (non-keyword) arguments[cite: 13]. Python packs them into an immutable `tuple`, which you can iterate over, unpack, or pass to built-in functions like `sum()`[cite: 13, 14].

```python
def add_numbers(*args):
    print(args)   # (5, 10, 15) -> collected as a tuple
    print(*args)  # 5 10 15     -> unpacked values
    return sum(args)

print(add_numbers(1, 2))           # 3
print(add_numbers(5, 10, 15))      # 30
```

## 2. `**kwargs` (Arbitrary Keyword Arguments)

Use `**kwargs` to pass any number of named (`key=value`) arguments[cite: 13]. Python packs them into a dictionary (`dict`)[cite: 13].

```python
def print_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_profile(name="Alice", age=28, role="Developer")
# name: Alice
# age: 28
# role: Developer
```

## 3. Unpacking When Calling Functions

You can also use `*` and `**` in a function **call** to unpack an existing list/tuple or dictionary into individual arguments[cite: 13].

```python
def display(a, b, c, name, city):
    print(a + b + c, name, city)

nums = [1, 2, 3]
info = {"name": "Bob", "city": "Bengaluru"}

display(*nums, **info)  # 6 Bob Bengaluru
```

## Key Rules & Details

* **Parameter ordering:** When combining standard parameters, `*args`, and `**kwargs` in a function definition, they must appear in this exact order: `def func(standard, *args, **kwargs):` (and any keyword-only parameters come after `*args`)[cite: 13].
* **Names are conventions:** The asterisks (`*` and `**`) do the actual packing and unpacking—you could write `*numbers` or `**options`, though `args` and `kwargs` are universal Python conventions[cite: 13].
* **Watch dictionary keys when unpacking:** When unpacking a `dict` with `**info`, its keys must match the target function's parameter names[cite: 13].
