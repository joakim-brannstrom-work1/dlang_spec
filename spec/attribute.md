# D Attributes Reference

## Overview

Attributes modify declarations in D. They can be applied in three forms:

```d
attribute declaration;     // affects the declaration

attribute:                 // affects all declarations until end of scope
   declaration;
   declaration;

attribute {                // affects all declarations in the block
   declaration;
   declaration;
}
```

Function attributes (`@nogc`, `nothrow`, `pure`) do not propagate inside aggregate declarations.

See also: `core.attribute` for other compiler-recognized attributes.

## Linkage Attributes

Linkage attributes specify the calling convention and name mangling:

| Linkage | Description |
|---------|-------------|
| `extern(C)` | C calling convention and mangling |
| `extern(D)` | D calling convention and mangling (default) |
| `extern(Windows)` | Windows stdcall convention (Win32 only; same as C on 64-bit) |
| `extern(System)` | Same as `Windows` on Windows, `C` on other platforms |
| `extern(C++)` | C++ calling convention and mangling |
| `extern(Objective-C)` | Objective-C calling convention |

```d
extern(C):
    int foo();   // call foo() with C conventions

extern(D):
    void bar();  // D conventions

extern(Windows):
    void* VirtualAlloc(void* lpAddress, uint dwSize, uint flAllocationType, uint flProtect);
```

Notes:
- `extern(C)` can be applied to any declaration type (struct, class, etc.) and is ignored where it doesn't apply
- For `static` member methods and `static` nested functions, `extern(C)` changes the calling convention but not the mangling
- A lone `extern` keyword (without linkage type) is a storage class meaning the symbol is defined elsewhere

### C++ Namespaces

The `extern(C++, QualifiedIdentifier)` form creates declarations in C++ namespaces:

```d
extern(C++, N) { void foo(); }  // refers to C++ namespace N { void foo(); }
```

Both qualified and unqualified access work. Ambiguities require qualification:

```d
extern(C++, N) { void foo(); void bar(); }
extern(C++, M) { void foo(); }

void main() {
    bar();     // OK (unambiguous)
    M.foo();   // OK (qualified)
    // foo();  // error — N.foo() or M.foo()?
}
```

Nested namespaces:

```d
extern(C++, N.M.R) { void foo(); }  // namespace N { namespace M { namespace R { void foo(); } } }
N.M.R.foo();
```

## align Attribute

Specifies alignment for variables, struct/union/class fields, and aggregate types:

```d
align(default):   // reset to default alignment (same as `align:`)
align(1):         // packed, no alignment
align(N):         // align to power-of-2 boundary N
```

```d
struct S {
    align(default):
        byte a;   // offset 0
        int b;    // offset 4
        long c;   // offset 8
}
static assert(S.alignof == 8);
static assert(S.sizeof == 16);

struct Packed {
    align(1):
        byte a;   // offset 0
        int b;    // offset 1
        long c;   // offset 5
}
static assert(Packed.sizeof == 13);
```

Override aggregate alignment from outside:

```d
align(2) struct S {
    align(1):
        byte a;   // offset 0
        int b;    // offset 1
        long c;   // offset 5
}
static assert(S.alignof == 2);
static assert(S.sizeof == 14);
```

Set per-field alignment:

```d
struct S {
    byte a;         // offset 0
    align(4) byte b;  // offset 4
    align(16) short c; // offset 16
}
static assert(S.alignof == 16);
static assert(S.sizeof == 32);
```

The `align` attribute resets to default when entering a function scope or non-anonymous aggregate, and is not inherited from base classes.

**Warning**: Do not align GC-allocated pointers to boundaries that are not multiples of `size_t`. The garbage collector assumes this alignment. Misaligned pointers cannot be modified in `@safe` code.

## deprecated Attribute

Marks a declaration as deprecated. The compiler can warn or error when deprecated symbols are used:

```d
deprecated {
    void oldFoo();
}

oldFoo();  // Deprecated: function oldFoo is deprecated
```

Provide a custom message:

```d
deprecated("Don't use bar") void oldBar();
oldBar();  // Deprecated: function oldBar is deprecated - Don't use bar
```

The message can be a string literal, manifest constant, or CTFE-able expression.

## @__future Attribute

Marks a new symbol that could cause a name clash in another module. The other module compiles but shows a deprecation warning, indicating the symbol will break existing code in the future.

Currently only methods that implicitly override a `@__future` base class method show a deprecation message.

See DIP1007 for details.

## Visibility Attributes

| Attribute | Description |
|-----------|-------------|
| `private` | Accessible only within the same module. Private member functions are implicitly `final` |
| `package` | Accessible from modules in the same package. Optionally takes a qualified package name: `package(MyPackage)` |
| `protected` | Accessible from same module or derived classes. Only valid inside classes. Protected instance members accessed through derived classes can only be accessed on the implicit `this` object |
| `public` | Accessible from anywhere within the executable. **Default visibility** |
| `export` | Symbol is exported from (or imported into) the executable/shared library/DLL |

### export

`export` on a definition exports the symbol; on a declaration it imports it:

```d
export int x = 3;      // definition, exporting x
export int y;           // definition, exporting y
export extern int z;    // declaration, importing z

export void f() { }     // definition, exporting f
export void g();        // declaration, importing g
```

## const Attribute

Changes the type from `T` to `const(T)`:

```d
const int foo = 7;
static assert(is(typeof(foo) == const(int)));
```

Can be applied to methods (C++-style trailing syntax also works):

```d
class C {
    const void foo();
    void bar() const;   // same as above
}
```

See also: [const type qualifier](../spec/const3.html).

## immutable Attribute

Changes the type from `T` to `immutable(T)`. Immutable data is compile-time or runtime constant and thread-safe.

See: [immutable storage class](../spec/const3.html) and [immutable type qualifier](../spec/const3.html).

## inout Attribute

Changes the type from `T` to `inout(T)`. Used for generic functions that preserve the constness of their arguments.

See: [inout](../spec/const3.html).

## shared Attribute

Marks data as shared between threads. Provides thread-safe access guarantees.

See: [shared](../spec/const3.html).

## __gshared Attribute

Marks global variables as shared across all threads (bypasses thread-local storage):

```d
int foo;            // Each thread has its own copy
__gshared int bar;  // Shared by all threads
```

Can also be applied to member and local variables (equivalent to `static` but thread-shared):

```d
class Foo {
    __gshared int bar;
}

int foo() {
    __gshared int bar = 0;
    return bar++;  // Not thread-safe
}
```

**Warning**: Unlike `shared`, `__gshared` provides no safeguards against data races. The programmer is responsible for synchronization. Disallowed in `@safe` code.

## synchronized

See [Synchronized Classes](../spec/class.html).

## @disable Attribute

Causes a compile-time error if the declaration is referenced:

```d
@disable int x;
@disable void foo();

void main() {
    x++;   // error: x is disabled
    foo(); // error: foo is disabled
}
```

Common uses:
- `@disable this();` inside a struct disallows default construction
- Disabling a struct copy constructor makes the struct non-copyable

## Function Safety Attributes

| Attribute | Description |
|-----------|-------------|
| `@safe` | Function is memory-safe; no pointer arithmetic, no raw memory access |
| `@trusted` | Function can call `@system` code but its interface is `@safe` |
| `@system` | Unrestricted; default safety level |

See [Function Safety](../spec/function.html).

Variables marked `@system` cannot be accessed from `@safe` code.

## @nogc Attribute

Function does not allocate memory via the garbage collector.

See [No-GC Functions](../spec/function.html).

## @property Attribute

Marks a function as a property function (can be called without parentheses).

See [Property Functions](../spec/function.html).

## nothrow Attribute

Function does not throw exceptions.

See [Nothrow Functions](../spec/function.html).

## pure Attribute

Function does not access or modify global/state data beyond its parameters.

See [Pure Functions](../spec/function.html).

## ref Attribute

Returns by reference instead of by value.

See [ref Storage Class](../spec/declaration.html).

## return Attribute

Used with function parameters:
- `return ref` — return reference parameters
- `return scope` — return scope parameters

See [Return Ref Parameters](../spec/function.html) and [Return Scope Parameters](../spec/function.html).

## static Attribute

- **Inside aggregates**: declaration belongs to the type, not any instance (no `this` reference). Static methods are never virtual. Static data has one instance per thread.
- **Nested functions/types**: cannot access variables in the parent scope
- **Inside functions**: local variable persists after function returns
- Does **not** mean file-local (use `private` for that)

```d
class Foo {
    static int x;
    static int bar() { return x; }
    int foobar() { return 7; }
}

Foo.x = 6;          // no instance needed
assert(Foo.bar() == 6);
// Foo.foobar();    // error: no instance

module foo;
int x = 3;          // x is global
private int y = 4;  // y is local to module foo
```

## auto Attribute

Enables type inference for variables and return type inference for functions:

```d
auto i = 6.8;  // i is double
```

See [Auto Functions](../spec/function.html).

## scope Attribute

Signifies a variable's pointer values will not escape the scope where the variable is declared:

```d
scope int* x;     // scope ignored: global variable

void main() {
    scope float y;     // scope ignored: no indirections
    scope int[2] z;    // scope ignored: static array is value type
    scope int[] w;     // scope dynamic array
}
```

Rules:
- Ignored for types without indirection
- Ignored for global variables
- Cannot be combined with `static`
- Local scope variables with indirection cannot be assigned to variables with longer lifetime

See [scope](../spec/function.html) for full details.

## abstract Attribute

Declares a class or function as abstract. Abstract classes cannot be instantiated. Abstract functions have no implementation and must be overridden in derived classes.

See [Abstract Classes](../spec/class.html).

## final Attribute

- **On classes**: prevents inheritance
- **On functions**: prevents overriding
- **On variables**: prevents reassignment (must be initialized)

See [Final Classes](../spec/class.html) and [Final Functions](../spec/function.html).

## override Attribute

Explicitly marks a function as overriding a base class virtual function. Compile error if no matching base function exists.

See [Override Functions](../spec/function.html).

## User-Defined Attributes

User-defined attributes (UDAs) are arbitrary expressions prefixed with `@` that can be attached to declarations and queried at compile time via `__traits(getAttributes, ...)`:

```d
@myAttribute int x;
@(SomeType!) int y;
```

See [User-Defined Attributes](../spec/attribute.html).

## pragma

Compiler-specific directives that can attach metadata or control compiler behavior:

```d
pragma(msg, "Compilation message");
pragma(mangle, "C_name") void dFunction();
pragma(inline) void alwaysInline();
```

See [Pragma](../spec/pragma.html) for full details.
