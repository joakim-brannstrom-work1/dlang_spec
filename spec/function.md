# Functions

## Function Declaration

```d
ReturnType function_name(ParameterList) FunctionAttributes {
    // function body
}

// Shortened function body (implies return)
ReturnType function_name(ParameterList) => expression;
```

A function without a body is a prototype, expected to have implementation elsewhere:
```d
int foo();  // prototype for external implementation
```

## Function Attributes

Common function attributes:
- `pure` - cannot access global/static mutable state
- `nothrow` - cannot throw exceptions
- `@safe` - safe code, no pointer arithmetic
- `@trusted` - can call @system code but remains safe
- `@system` - unrestricted code
- `final` - cannot be overridden
- `override` - overrides base class function
- `abstract` - no implementation, must be overridden
- `static` - static member function
- `const`, `immutable`, `inout`, `shared` - type qualifiers

## Pure Functions

### Strongly Pure
No parameters with mutable indirections; cannot modify any external state:
```d
pure size_t foo(immutable(int)[] arr, int num) {
    return arr.length;
}
```

### Weakly Pure
Has parameters with mutable indirections; can modify state transitively:
```d
pure size_t foo(int[] arr) {
    arr[] += 1;  // modifies through mutable parameter
    return arr.length;
}
```

### Pure Factory
Strongly pure function returning newly allocated mutable data, implicitly castable to `immutable`:
```d
pure List* make(int a, int b) {
    auto result = new List(a, null);
    result.next = new List(b, null);
    return result;
}

immutable ilist = make(1, 2);  // implicitly castable
```

## Function Contracts

### Preconditions (in)
```d
void foo(int x)
in (x > 0, "x must be positive")
{
    // function body
}

// Block form
void bar(int x)
in {
    assert(x > 0, "x must be positive");
}
do {
    // function body
}
```

### Postconditions (out)
```d
int foo(int x)
out (result; result > 0, "result must be positive")
{
    return x + 1;
}

// Block form
int bar(int x)
out (result) {
    assert(result > 0, "result must be positive");
}
do {
    return x + 1;
}
```

**Note:** Contracts can be disabled at compile time; avoid side effects in contracts.

## Parameter Storage Classes

### in
Input parameter, behaves as `const scope`:
```d
void foo(in int x) {
    // x is read-only
}
```

### out
Output parameter, initialized to default value before function call:
```d
void foo(out int x) {
    x = 5;  // caller sees this change
}
```

### ref
Reference parameter, must be lvalue:
```d
void inc(ref int x) {
    x += 1;  // modifies caller's variable
}
```

### lazy
Deferred evaluation, not evaluated until used:
```d
void foo(lazy int x) {
    // x not evaluated until referenced
}
```

### scope
Reference parameter that must not escape the function:
```d
@safe void foo(scope int* p) {
    // p cannot be stored globally
}
```

### return
Used with ref functions to ensure returned reference doesn't outlive argument:
```d
ref int identity(return ref int x) {
    return x;
}
```

### return scope
Can only escape via function's return value:
```d
int* foo(return scope int* p) {
    return p;  // ok
    // gp = p;  // error: escapes to global
}
```

## Function Overriding

```d
class Base {
    virtual void foo() { }
}

class Derived : Base {
    override void foo() { }  // overrides Base.foo
}
```

- Overriding functions inherit unspecified attributes from overridden function
- Can be covariant (return type implicitly convertible)
- Cannot use `@disable` or `deprecated` on overriding functions
- Preconditions can be loosened; postconditions can be tightened

## Function Overloading

Functions at the same scope with same name but different parameter types form an overload set:
```d
void foo() { }
void foo(int x) { }
void foo(int x, int y) { }
```

## Variadic Functions

```d
void foo(int x, ...) {
    // C-style variadic
}

// Type-safe variadic with templates
auto sum(T...)(T args) {
    return args.sum;
}
```

## Nested Functions

Functions defined inside other functions can access enclosing scope:
```d
void outer() {
    int x = 5;
    
    void inner() {
        writeln(x);  // captures x
    }
}
```

## Delegates

Function references with context:
```d
void foo(int delegate() dg) {
    auto result = dg();
}

void main() {
    int x = 5;
    foo(() => x);  // lambda delegate
}
```

## Special Functions

### main
Entry point:
```d
void main() { }
void main(string[] args) { }
int main() { return 0; }
```

### Static Constructors/Destructors
```d
static this() {
    // runs before main, once per thread
}

static ~this() {
    // runs after main, once per thread
}
```

### shared static constructors
```d
shared static this() {
    // runs once for entire program
}

shared static ~this() {
    // runs once for entire program
}
```

## Best Practices

1. Use `pure` for functions without side effects
2. Use `@safe` for memory-safe code
3. Prefer `in` for read-only parameters
4. Use `ref` for output parameters to avoid copies
5. Use contracts for documentation and debugging
6. Mark override functions with `override` attribute
7. Use `final` to prevent overriding when appropriate
8. Prefer delegates over function pointers for D code
