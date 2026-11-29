# BetterC

## Overview

BetterC is a subset of D designed for linking D functions and libraries into C programs. While linking C into D is straightforward, linking D into C normally requires the D runtime library and a D `main()` for proper initialization. BetterC eliminates this requirement.

Enable with the `-betterC` compiler flag. When enabled, the predefined version `D_BetterC` is available for conditional compilation.

## Purpose

BetterC simplifies embedding D libraries in C projects by:

1. Simplifying build-system integration
2. Removing the need for Druntime initialization
3. Eliminating the GC, making manual memory management straightforward

**Note**: BetterC and ImportC are different. ImportC is a C compiler. BetterC is a subset of D that relies only on the C Standard library.

## Basic Usage

Write a C-compatible `main()` entry point:

```d
extern(C) void main()
{
    import core.stdc.stdio : printf;
    printf("Hello betterC\n");
}
```

Compile with: `dmd -betterC hello.d`

## Available Features

Nearly the full D language remains available in BetterC:

1. Unrestricted compile-time features (CTFE, templates)
2. Full metaprogramming facilities
3. Nested functions, nested structs, delegates, and lambdas
4. Member functions, constructors, destructors, operator overloading
5. Full module system
6. Array slicing and bounds checking (on static arrays and pointers)
7. RAII (works without exceptions via postblits and scope guards)
8. `scope(exit)` and other scope guards
9. Memory safety protections (`@safe`, `@trusted`, `@system`)
10. Interfacing to C++
11. COM classes and C++ classes
12. `assert` failures directed to C runtime's `assert`
13. `switch` with strings and `final switch`
14. `unittest` blocks
15. `printf` format validation

## Running Unit Tests

While `unittest` blocks work normally, in `-betterC` mode they can be collected via `__traits(getUnitTests, ...)`:

```d
unittest
{
    assert(0);  // will fail
}

extern(C) void main()
{
    static foreach(u; __traits(getUnitTests, __traits(parent, main)))
        u();
}
```

In BetterC, `assert` uses the C runtime's `assert` instead of Druntime's.

## Unavailable Features

The following D features are **not** available in BetterC:

1. **Garbage Collection** — no GC allocations
2. **TypeInfo and ModuleInfo** — no runtime type information
3. **Classes** — no D class support (use structs instead)
4. **Built-in threading** — no `core.thread`
5. **Dynamic arrays** — slices of static arrays and pointers work, but no GC-allocated dynamic arrays
6. **Associative arrays** — no hash maps (use external implementations)
7. **Exceptions** — no `try`/`catch`/`throw`
8. **Synchronization** — no `synchronized` or `core.sync`
9. **Static module constructors/destructors** — no `static this()` or `static ~this()`

## Use Cases

- Constrained environments (embedded systems, OS kernels)
- Libraries linked into C projects
- Applications requiring deterministic memory management
- Projects where GC overhead is unacceptable
