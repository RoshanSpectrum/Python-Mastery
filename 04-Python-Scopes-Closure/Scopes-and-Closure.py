# --- LEGB Lookup Order ---
scope_label = "Global"  # Module-level (Global) variable


def outer_legb():
    scope_label = "Enclosing"  # Enclosing function variable

    def inner_legb():
        scope_label = "Local"  # Local function variable
        print("Inner (Local):", scope_label)

    inner_legb()
    print("Outer (Enclosing):", scope_label)


outer_legb()
print("Module (Global):", scope_label)
print("Built-in example (len):", len([1, 2, 3]))  # Resolved from Built-in scope


# --- Modifying Global Variable with `global` ---
global_counter = 0


def increment_global():
    global global_counter  # Rebinds top-level global_counter instead of creating a local one
    global_counter += 1


increment_global()
increment_global()
print("Global counter:", global_counter)


# --- Modifying Enclosing Variable with `nonlocal` ---
def outer_nonlocal():
    enclosing_count = 0

    def inner_nonlocal():
        nonlocal enclosing_count  # Rebinds enclosing_count in outer_nonlocal
        enclosing_count += 1
        return enclosing_count

    print("Call 1:", inner_nonlocal())
    print("Call 2:", inner_nonlocal())


outer_nonlocal()


# --- Closure: Multiplier Factory ---
def make_multiplier(factor):
    # `factor` is captured by `multiply` and persists after `make_multiplier` finishes
    def multiply(number):
        return number * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

print("Double 6:", double(6))
print("Triple 6:", triple(6))
print("Stored closure value for `double`:", double.__closure__[0].cell_contents)


# --- Closure: Stateful Counter ---
def make_counter(start=0):
    count = start

    def next_value():
        nonlocal count  # Updates captured `count` across calls
        count += 1
        return count

    return next_value


counter = make_counter(10)
print("Counter:", counter())
print("Counter:", counter())
print("Counter:", counter())
