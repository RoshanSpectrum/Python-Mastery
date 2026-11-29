# `yield` and Generator Functions in Python

Using `yield` turns a function into a **generator function**. Instead of running to completion and returning one value or list at once, it returns a **generator object** (an iterator) that produces values one at a time on demand[cite: 11, 12].

## How `yield` Works

- **Lazy start:** Calling a generator function does not run its body right away; it creates and returns a generator object[cite: 11, 12].
- **Pause and resume:** When `yield` is reached, it yields a value and pauses execution, saving local variables and state until the next value is requested (`next()` or a `for` loop)[cite: 11, 12].
- **Contrast with `return`:** `return` exits the function immediately, whereas `yield` suspends it so execution can resume later[cite: 11, 12]. *(Note: If a loop uses `return i` on the first pass instead of `yield i`, looping over the result raises a `TypeError` because a single returned value like an `int` isn't iterable[cite: 12].)*
- **Contrast with recursion:** Recursion solves a problem by having a function call itself on a smaller input; `yield` pauses and resumes a function's execution step by step[cite: 12].

## Stepping Through Execution (`next()` and State)

```python
y = 0

def my_func():
    global y
    y = 10
    yield "Hello"
    y = 20
    yield 51
    y = 30
    yield "Good Bye"

gen = my_func()
print("At this point, y is still:", y)  # At this point, y is still: 0

next(gen)
print("Now, y is:", y)                   # Now, y is: 10

next(gen)
print("Now, y is:", y)                   # Now, y is: 20

next(gen)
print("Now, y is:", y)                   # Now, y is: 30
```

## Practical Examples

### 1. Iterating Over Generated Values

```python
def numbers():
    yield 1
    yield 2
    yield 3

for num in numbers():
    print(num)
```

### 2. Generating Even Numbers Lazily

```python
def even_generator(limit):
    for i in range(2, limit + 1, 2):
        yield i

for num in even_generator(10):
    print(num)  # 2, 4, 6, 8, 10
```

### 3. Infinite Sequence with a Throwaway Loop Variable (`_`)

`_` is commonly used as a variable name when you don't need the loop index value[cite: 12].

```python
def infinite_sequence():
    n = 0
    while True:
        yield n
        n += 1

gen = infinite_sequence()
for _ in range(10):
    print(next(gen), end=" ")  # 0 1 2 3 4 5 6 7 8 9
```

### 4. Yielding Matches for Aggregation (`sum()`)

```python
def match_keyword(text, keyword):
    for word in text.split():
        if word == keyword:
            yield 1

txt = "geeks for geeks"
print(sum(match_keyword(txt, "geeks")))  # 2
```

## Pros and Cons

| Pros | Cons |
| :--- | :--- |
| **Memory efficient:** Produces one item at a time instead of building a full list in memory | **Readability/complexity:** Flow control can feel less straightforward than standard functions for beginners. |
| **Lazy evaluation:** Computes values only when requested (great for streams or large datasets). | **State tracking:** Must be careful when managing state across pauses. |
| **State retention:** Preserves local variables and execution spot between steps. | **No random access:** Does not support indexing (`gen[0]`) or slicing like a list. |
