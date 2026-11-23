# 01. Python Introduction & Internal Working 

> Understanding how Python code is written, compiled, and executed internally.

## 1. Getting Started with Python

Python is a high-level, general-purpose programming language known for its simple syntax, readability, and versatility.

It supports multiple programming paradigms, including procedural, object-oriented, and functional programming.

### First Python Program

```python
print("Hello, World!")
```

**Output:**
```text
Hello, World!
```

The `print()` function is a built-in Python function used to display information on the screen.

### Understanding Functions

```python
def display(n):
    print(n)

display("Hello, World!")
```

**Output:**
```text
Hello, World!
```

- `def` is used to define a function.
- `display` is the function name.
- `n` is a parameter that receives the supplied value.
- `print(n)` displays the received value.
- `display("Hello, World!")` calls the function.

**Important observation:**

```python
print(display("Hello, World!"))
```

Output:
```text
Hello, World!
None
```

Why?

1. `display("Hello, World!")` executes the function and prints `Hello, World!`.
2. The function does not explicitly return anything.
3. Python functions return `None` by default.
4. The outer `print()` displays that returned `None`.

---

# 2. Python's Internal Working

One of the interesting things about Python is that the code we write is not directly executed as native machine instructions.

In the standard CPython implementation, Python follows a compilation and interpretation process.

### Python Execution Pipeline

```text
       Python Source Code
             (.py)
               |
               |
               v
       Compilation Stage
               |
               v
          Bytecode
               |
               |
               v
       Python Virtual Machine
              (PVM)
               |
               v
          Execution
               |
               v
             Output
```

### Step 1: Compilation to Bytecode

Python source code (`.py`) is compiled into an intermediate representation called **Bytecode**.

Bytecode consists of low-level instructions understood by the Python interpreter.

Important points:

- Bytecode is an intermediate representation.
- It is not native machine code.
- It is specific to a Python implementation and generally to a Python version.
- It is executed by the Python Virtual Machine.

**Remember:**

Bytecode and machine code are not the same thing.

| Bytecode | Machine Code |
|---|---|
| Intermediate instructions | Native processor instructions |
| Executed by a virtual machine | Executed directly by the CPU |
| Python implementation-specific | CPU architecture-specific |
| Not directly executed as native CPU instructions | Directly understood by the processor |

### Step 2: Python Virtual Machine (PVM)

The Python Virtual Machine is the execution engine responsible for executing Python bytecode.

Think of it as the component that processes bytecode instructions and performs the required operations.

Key responsibilities:

- Reads and executes bytecode instructions.
- Performs operations requested by the instructions.
- Manages execution flow.
- Works as part of the Python runtime environment.

**Important:** The PVM is not a separate hardware machine. It is a software-based execution environment within the Python implementation.

---

# 3. Python Bytecode & .pyc Files

Python can store compiled bytecode in files with the `.pyc` extension.

These files are commonly called compiled Python files or bytecode cache files.

### Where are .pyc files stored?

Python generally stores cached bytecode for imported modules inside a special directory:

```text
__pycache__/
```

Example:

```text
Python-Mastery/
│
├── hello.py
│
└── __pycache__/
    └── hello.cpython-312.pyc
```

Here:

- `hello.py` → Original Python source file.
- `__pycache__` → Directory containing cached bytecode.
- `hello.cpython-312.pyc` → Compiled bytecode cache associated with CPython 3.12.

### Important observations

1. Python can reuse cached bytecode instead of recompiling an unchanged imported module every time.
2. When the source changes, Python checks whether the cached bytecode is still valid.
3. Cache filenames can contain implementation and version information.
4. `.pyc` files are generally generated for imported modules.
5. A top-level Python script executed directly is not normally cached in `__pycache__` just because it was executed.

**Remember:**

`.pyc` files are bytecode cache files, not native executable files.

---

# 4. Python Interpreter & Implementations

Python has different implementations. Each implementation provides a way to execute Python programs.

Some well-known implementations include:

| Implementation | Description |
|---|---|
| CPython | The standard and most widely used Python implementation, written primarily in C. |
| PyPy | An alternative implementation known for its Just-In-Time (JIT) compilation. |
| Jython | Python implementation designed to run on the Java platform. |
| IronPython | Python implementation designed for the .NET ecosystem. |
| Stackless Python | An implementation focused on lightweight concurrency and task scheduling. |

### CPython

CPython is the reference implementation and the most commonly used implementation of Python.

When we install Python from the official Python website, we generally install CPython.

Its execution process involves:

1. Reading Python source code.
2. Compiling it into bytecode.
3. Executing bytecode through its evaluation engine.

---

# 5. Important Technical Observations

| Concept | Key Understanding |
|---|---|
| Source Code | Human-readable Python code written in `.py` files. |
| Compilation | Converts source code into bytecode in CPython. |
| Bytecode | Intermediate instructions executed by the Python runtime. |
| PVM | Executes Python bytecode. |
| Machine Code | Native instructions understood by the processor. |
| `.pyc` | Stores cached compiled bytecode. |
| `__pycache__` | Directory used to store bytecode cache files. |
| CPython | Standard and most widely used Python implementation. |

### Golden Notes ⭐

- Python is commonly described as an interpreted language, but CPython also performs compilation into bytecode.
- Python bytecode is not machine code.
- The PVM is a software execution engine, not a physical virtual machine.
- CPython compiles source code into bytecode before executing it.
- Bytecode caching can reduce repeated compilation work for imported modules.
- Different Python implementations can execute Python programs using different internal approaches.

---

## 6. Quick Revision

```text
Python Source Code (.py)
          |
          v
      Compilation
          |
          v
       Bytecode
          |
          v
 Python Virtual Machine
          |
          v
       Execution
          |
          v
         Output
```

**Core takeaway:**

Python makes programming easier at the source-code level, while its internal execution machinery handles the conversion and execution of instructions.
