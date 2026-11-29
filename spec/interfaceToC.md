# Interfacing to C

D is designed to call C functions directly without wrapper functions, matching the C compiler's data types, layouts, and calling conventions.

The [ImportC](../spec/importc.html) compiler extension allows importing or compiling `.c` files directly.

## Calling C Functions

C functions must be declared with the appropriate linkage (usually `extern(C)`):

```d
extern (C) int strcmp(const char* string1, const char* string2);
```

Then called normally:

```d
import std.string;
int myDfunction(char[] s)
{
    return strcmp(std.string.toStringz(s), "foo");
}
```

Key points:
- C functions cannot be overloaded with another C function with the same name
- No `__cdecl`, `__stdcall`, `__declspec` etc. in D; use linkage attributes like `extern(C)`
- No `volatile` modifier in D; drop the keyword from C declarations
- Strings are not 0-terminated in D, but string literals are

## Calling D from C

D functions can be called from C if declared with compatible linkage:

```d
extern (C)
{
    void myfunc(int a, int b)
    {
        // ...
    }
}
```

## Memory Management

C manages memory with `malloc()`/`free()`. D uses garbage collection but can explicitly allocate:

```d
import core.stdc.stdlib;
auto p = malloc(size);
// ...
free(p);
```

When passing GC-allocated memory to C, ensure it won't be collected:
- Make a copy with `malloc()`
- Keep a pointer on the stack (GC scans stacks)
- Keep a pointer in static data (GC scans static data)
- Register with `std.gc.addRoot()` or `std.gc.addRange()`

An interior pointer to the block is sufficient for GC tracking. The GC does not scan stacks of threads not created by the D Thread interface.

## D and C Type Equivalence

| D Type | C Type |
|--------|--------|
| `void` | `void` |
| `byte` | `signed char` |
| `ubyte` | `unsigned char` |
| `char` | `char` (unsigned in D) |
| `wchar` | `wchar_t` (when sizeof is 2) |
| `dchar` | `wchar_t` (when sizeof is 4) |
| `short` | `short` |
| `ushort` | `unsigned short` |
| `int` | `int` |
| `uint` | `unsigned` |
| `core.stdc.config.c_long` | `long` |
| `long` | `long long` (32-bit) / `long` (64-bit) |
| `core.stdc.config.c_ulong` | `unsigned long` |
| `ulong` | `unsigned long long` (32-bit) / `unsigned long` (64-bit) |
| `core.stdc.stdint.intptr_t` | `intptr_t` |
| `core.stdc.stdint.uintptr_t` | `uintptr_t` |
| `float` | `float` |
| `double` | `double` |
| `real` | `long double` |
| `cdouble` | `double _Complex` |
| `creal` | `long double _Complex` |
| `struct` | `struct` |
| `union` | `union` |
| `enum` | `enum` |
| `type*` | `type*` |
| `size_t` | `size_t` |
| `ptrdiff_t` | `ptrdiff_t` |

No D equivalents for: `class`, `type[]` (dynamic arrays), `type[type]` (associative arrays), `type delegate(params)`.

## Array Passing

In C, arrays are passed as pointers. In D, static arrays are passed by value. Adjust prototypes:

| D type | C type |
|--------|--------|
| `T*` | `T[]` |
| `ref T[dim]` | `T[dim]` |

```c
void foo(int a[3]) { ... }  // C code
```

```d
extern (C) void foo(ref int[3] a);  // D prototype
```

## printf()

```d
import core.stdc.stdio;
printf("hello world\n");
```

D compiler checks format specifiers against arguments (per C99 spec 7.19.6.1). Diagnosed incompatibilities:
- Incompatible sizes
- Dereferencing non-pointer arguments
- Insufficient arguments
- Struct, array, and slice arguments
- Non-pointer arguments to `%s`
- Non-standard formats

### Printing D Strings

```d
string s = "betty";
printf("hello %.*s\n", cast(int) s.length, s.ptr);
```

### size_t and ptrdiff_t

Use `%zu` and `%td` format specifiers respectively:

```d
import core.stdc.stdio : printf;
int* p = new int, q = new int;
printf("size of an int is %zu, pointer difference is %td\n", int.sizeof, p - q);
```

### Non-Standard Formats

Non-standard format specifiers in string literals are rejected. Workaround:

```d
const char* format = "value: %K\n";
printf(format, value);
```

For modern formatted output, use `std.stdio.writef()`.

## Structs and Unions

D supports explicit alignment attributes to match C packing. D does not support bit fields; use `std.bitmanip.bitfields` or shift/mask operations.

Anonymous structs in C require named structs in D:

```c
union Info  // C code
{
    struct { char *name; } file;
};
```

```d
union Info  // D code
{
    private struct File { char* name; }
    File file;
}
```

## Callbacks

D can call C callbacks and provide callbacks to C code:

```c
void someFunc(void *arg) { printf("Called someFunc!\n"); }
typedef void (*Callback)(void *);
extern "C" Callback getCallback(void) { return someFunc; }
```

```d
extern(C) alias Callback = void function(void*);
extern(C) Callback getCallback();
void main()
{
    auto cb = getCallback();
    cb(null);
}
```

D providing callback to C:

```c
extern "C" void printer(int (*callback)(int, int))
{
    printf("calling callback with 2 and 4 returns: %d\n", callback(2, 4));
}
```

```d
extern(C) alias Callback = int function(int, int);
extern(C) void printer(Callback callback);
extern(C) int sum(int x, int y) { return x + y; }
void main()
{
    printer(&sum);
}
```

## C Globals

C globals can be accessed directly from D with C naming conventions.

## Best Practices

1. Use `extern(C)` for all C interop declarations
2. Use `core.stdc` modules for standard library bindings
3. Check for existing bindings in Deimos Project or Phobos
4. Use `toStringz()` to convert D strings to C-compatible null-terminated strings
5. Use `malloc()`/`free()` for memory passed across C/D boundaries
6. Match struct alignment explicitly when interfacing with C structs
7. Prefer `std.stdio.writef()` over `printf()` for D-native formatted output
