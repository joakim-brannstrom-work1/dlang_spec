# Memory-Safe-D-Spec

*Memory Safety* for a program is defined as it being impossible for the program to corrupt memory. The safe subset of D consists only of programming language features that are guaranteed to never result in memory corruption.

Memory-safe code cannot use certain language features, such as:
- Casts that break the type system
- Modification of pointer values
- Taking the address of a local variable or function parameter

## Function Safety Categories

There are three categories of functions from the perspective of memory safety:

### @system functions

May perform any operation legal from the perspective of the language, including inherently memory unsafe operations such as pointer casts or pointer arithmetic. However, compile-time known memory-corrupting operations (e.g., indexing a static array out of bounds) can still raise an error.

@system functions may not be called directly from @safe functions.

### @trusted functions

Must have a safe interface, as they can be called from @safe functions. Internally they have all the capabilities of @system functions. They should be very limited in scope.

Typical uses include wrapping system calls that take buffer pointer and length arguments separately so that @safe functions may call them with arrays.

### @safe functions

Have restrictions on what they may do and are intended to disallow operations that may cause memory corruption.

The @safe attribute can be inferred when the compiler has the function body available, such as with templates.

Array bounds checks are necessary to enforce memory safety, so these are enabled (by default) for @safe code even in **-release** mode.

## Pointer Parameter Attributes

The function parameter attributes `return` and `scope` are used to track what happens to low-level pointers passed to functions. Such pointers include: raw pointers, arrays, `this`, classes, `ref` parameters, delegate/lazy parameters, and aggregates containing a pointer.

### return ref

The `return ref` attributes on a parameter indicate:
- A pointer derived from the parameter's address may be returned from the function (e.g., returning the parameter by reference)
- A pointer derived from the parameter's address may be stored in the first parameter of a function returning `void`, *iff* the first parameter is `ref`. The `this` reference is considered the first parameter of a method

### scope

`scope` ensures that no references to the pointed-to object are retained in global variables or pointers passed to the function (and recursively to other functions called in the function). Variables in the function body and parameter list that are `scope` may have their allocations elided as a result.

### return scope

The `return scope` attributes on a parameter indicate:
- A pointer derived from that parameter may be returned from the function
- A pointer derived from that parameter may be stored in the first parameter of a function returning `void`, *iff* the first parameter is `ref`. The `this` reference is considered the first parameter of a method

**Rationale:** The second case is to support UFCS, property setters and non-member functions (e.g., `put` used like `put(dest, source)`).

These attributes may appear after the formal parameter list of a method, in which case they apply to the `this` reference. For constructors, `return` applies to the (implicitly returned) `this` reference.

`return` or `scope` is ignored when applied to a type that is not a low-level pointer.

**Note:** Checks for `scope` parameters are currently enabled only for @safe code compiled with the `-dip1000` command-line flag.

## Important Note

Memory safety does not imply that code is portable, uses only sound programming practices, is free of byte order dependencies, or other bugs. It is focused only on eliminating memory corruption possibilities.
