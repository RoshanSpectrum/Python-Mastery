# Variable Scope and Closures in Python

Understanding how Python looks up names and retains state across function calls is key to writing bug-free functions and mastering decorators later on.

---

## 1. Variable Scope & The LEGB Rule

**Scope** defines the region of code where a variable name is recognized and accessible. Whenever you reference a variable, Python searches through four nested layers in strict **LEGB** order—stopping at the first match:

```text
+-----------------------------------------------------------------------+
| 4. Built-in (B) : Pre-loaded names (len, sum, print, int, Exception)  |
|   +---------------------------------------------------------------+   |
|   | 3. Global (G) : Module/file top-level variables & imports     |   |
|   |   +-------------------------------------------------------+   |   |
|   |   | 2. Enclosing (E) : Outer function's local variables   |   |   |
|   |   |   +-----------------------------------------------+   |   |   |
|   |   |   | 1. Local (L) : Current function's variables   |   |   |   |
|   |   |   +-----------------------------------------------+   |   |   |
|   |   +-------------------------------------------------------+   |   |
|   +---------------------------------------------------------------+   |
+-----------------------------------------------------------------------+
 Lookup Direction:  Local (1) ---> Enclosing (2) ---> Global (3) ---> Built-in (4)
```

### Example of LEGB Resolution

```python
x = "Global"

def outer():
    x = "Enclosing"

    def inner():
        x = "Local"
        print("Inside inner:", x)  # Finds Local first

    inner()
    print("Inside outer:", x)      # Finds Enclosing

outer()
print("At module level:", x)       # Finds Global
```

```text
Output:
Inside inner: Local
Inside outer: Enclosing
At module level: Global
```

> **Trap to avoid:** Do not name variables `list`, `str`, `sum`, or `len`. Doing so creates a Local or Global variable that shadows the **Built-in** name and breaks later calls to that built-in function.

---

## 2. Modifying Outer Variables: `global` vs. `nonlocal`

By default, assigning a value (`x = 10`) inside a function **creates a new local variable** rather than modifying an outer one. Reading an outer variable works automatically; mutating or rebinding it requires explicit keywords.

| Keyword | Target Scope | Where Used | Effect |
| :--- | :--- | :--- | :--- |
| `global` | Module (Global) | Inside any function | Lets you rebind a top-level module variable |
| `nonlocal` | Nearest Enclosing Function | Inside a nested (inner) function | Lets you rebind a variable from an outer function (not global) |

```python
count = 0  # Global

def increment_global():
    global count
    count += 1

def outer_counter():
    step = 0  # Enclosing

    def inner_step():
        nonlocal step
        step += 1
        return step

    return inner_step()

increment_global()
print(count)            # 1
print(outer_counter())  # 1
```

> **Note:** Without `global` or `nonlocal`, running `count += 1` inside a function raises `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value`.

---

## 3. Closures: How They Work Under the Hood

A **closure** happens when a nested (inner) function remembers and accesses variables from its enclosing function's scope **even after the outer function has finished executing**.

### Step-by-Step Lifecycle of a Closure

```text
1. Call outer(factor=2)
   +-----------------------------------+
   | outer stack frame created         |
   |   factor = 2                      |
   |   def multiply(n): return n * factor
   +-----------------------------------+
                    |
                    v
2. outer() returns `multiply` and its stack frame exits
   +-----------------------------------+
   | multiply function object          |
   |   __closure__ ---> [ Cell: factor=2 ]  <-- Kept alive in memory!
   +-----------------------------------+
                    |
                    v
3. Call double(5) later
   multiply looks up `n` (5, Local) and `factor` (2, Closure Cell) -> returns 10
```

### Three Conditions for a Closure

1. There is a **nested function** defined inside an outer function.
2. The nested function **references a variable** from the enclosing function's scope.
3. The outer function **returns the nested function** (without calling it).

### Practical Closure Example: Function Factory

```python
def make_multiplier(factor):
    # `factor` lives in the Enclosing scope
    def multiply(number):
        return number * factor  # Remembers `factor`
    return multiply             # Return function object, NOT multiply()

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))   # 10
print(triple(5))   # 15

# Inspecting the stored closure cell
print(double.__closure__[0].cell_contents)  # 2
```

### Practical Closure Example: Stateful Counter (Without Classes)

Closures paired with `nonlocal` let you encapsulate private state cleanly:

```python
def create_counter():
    total = 0

    def increment():
        nonlocal total
        total += 1
        return total

    return increment

hits = create_counter()
print(hits())  # 1
print(hits())  # 2
print(hits())  # 3
```

## Notes

- **LEGB** resolves lookups from innermost (`Local`) to outermost (`Built-in`).
- Use `global` to rebind module-level variables and `nonlocal` to rebind enclosing-function variables.
- A **closure** packages a function together with its enclosing variables (`__closure__`), preserving state across calls without relying on global variables.
